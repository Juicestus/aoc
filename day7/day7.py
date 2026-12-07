
exps = {}
eqs = []#p2
def add(pt, dx, dy):
    return (pt[0] + dx, pt[1] + dy)

def between(a, b):
    dx = b[0] - a[0]
    dy = b[1] - a[1]
    dx = dx / 2
    dy = dy / 2
    return (a[0] + dx, a[1] + dy)


for l in open('real.input.txt', 'r'):
    l = l.strip()
    
    if "is at" in l:
        p = l.split(" is at ")
        v = p[0]
        k = p[-1].split(',')
        # exps[v] = lambda: pt
        exps[v] = ('at', int(k[0]), int(k[1]))
        eqs.append((v, 'at', int(k[0]), int(k[1])))
        
    elif "from" in l:
        p = l.split(" is ")
        v = p[0]
        p = p[-1].split(' from ')
        k = p[0].split(',')
        dx = int(k[0])
        dy = int(k[1])
        a = p[-1]
        # exps[v] = lambda: add(exps[a](), dx, dy)
        exps[v] = ('add', a, dx, dy)
        eqs.append((v, 'add', a, dx, dy))

    elif "is between" in l:
        p = l.split(" is between ")
        v = p[0]
        a, b = p[-1].split(' and ')
        # exps[v] = lambda: between(exps[a](), exps[b]())
        exps[v] = ('between', a, b)
        eqs.append((v, 'between', a, b))
        
# print(exps['SHOVEL']())

#part 1
dp = {}

def call(v):
    e = exps[v]
    print(e)
    if v in dp:
        return dp[v]
    a = None
    if e[0] == 'at':
        a = (e[1], e[2])
    elif e[0] == 'add':
        a = add(call(e[1]), e[2], e[3])
    elif e[0] == 'between':
        a = between(call(e[1]), call(e[2]))
    dp[v] = a
    return a
        
# x, y = call('SHOVEL')
# x, y = call('X')
# print(x, y)
# print(str(round(x)) + ',' + str(round(y)))
 
        
#part 2
import numpy as np
#cols
names = exps.keys()
idx = {}
for eq in eqs:
    for n in eq[:1] + eq[2:]:
        if isinstance(n, str):
            if n not in idx:
                idx[n] = len(idx)

A = np.zeros((len(eqs), len(idx)))
B = np.zeros((len(eqs), 2))
for r, eq in enumerate(eqs):
    v = idx[eq[0]]
    if eq[1] == 'at':
        # v = B = (x, y)
        A[r, v] = 1
        B[r, 0] = eq[2]
        B[r, 1] = eq[3]
    elif eq[1] == 'add':
        # 1v + -1a = (dx, dy)
        A[r, v] += 1
        a = idx[eq[2]]
        A[r, a] -= 1
        B[r, 0] = eq[3]
        B[r, 1] = eq[4]
    elif eq[1] == 'between':
        # 2v - 1a - 1b = (0, 0)
        # 2v = 1a + 1b
        # v = (a + b)/2 
        A[r, v] = 2
        a = idx[eq[2]]
        b = idx[eq[3]]
        A[r, a] -= 1
        A[r, b] -= 1
     
 
#shit is way overdetermined so use OLS
soln = np.linalg.lstsq(A, B)[0]
x, y = soln[idx['X']]
print(x, y)
print(str(round(x)) + ',' + str(round(y)))