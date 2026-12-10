r = open('real.input.txt', 'r').read()
g = [list(l.strip()) for l in r.strip().split('\n')]
m, n = len(g), len(g[0])

def G(i, j):
    if i >= m or i < 0: return '#'
    if j >= n or j < 0: return '#'
    return g[i][j]

def P(i, j):
    if i >= m or i < 0: return set()
    if j >= n or j < 0: return set()
    return p[i][j]




traces = {
    #sorted
    'ab': '|',
    'ar': 'L',
    'al': 'J',
    'br': 'F',
    'bl': '7',
    'lr': '-'
}

cost = {
    '|': 2,
    'L': 11,
    'J': 13,
    'F': 5, 
    '7': 7, 
    '-': 3
}

pset = set(cost.keys())

# p = [[pset.copy() for _ in range(n)] for _ in range(m)]
    
def opts(i,j):
    c = g[i][j]
    if c in cost: 
        return {c}
    elif c == '#':
        return set()
    return pset.copy()

p = [[opts(i, j) for j in range(n)] for i in range(m)]


while True:
    solved = 0
    for i in range(m):
        for j in range(n):
            if G(i, j) != '.':
                continue
            
            above = (i-1, j)
            below = (i+1, j)
            right = (i, j+1)
            left = (i, j-1)
            
            def trim(pt, inset, goset):
                nebtrace = G(pt[0], pt[1])
                nebopts = P(pt[0], pt[1])
                
                if nebtrace in inset or (nebopts and nebopts <= inset):
                    p[i][j] &= goset
                elif nebtrace != '.' or not (nebopts & inset):
                    p[i][j] -= goset
                
            noptsb4 = len(P(i,j))
            
             
            trim(above, {'F', '7', '|'}, {'|', 'L', 'J'})
            trim(below, {'L', 'J', '|'}, {'|', 'F', '7'})
            trim(right, {'7', 'J', '-'}, {'-', 'F', 'L'})
            trim(left, {'F', 'L', '-'}, {'-', '7', 'J'})
            
            nopts = len(P(i,j))
            if nopts == 0:
                #cry
                print('cry')
            if nopts < noptsb4:
                solved += 1#fewer opts
            if nopts == 1:
                g[i][j] = list(p[i][j])[0]
          
                
    if solved == 0:
        break 
            
            
#printb 
for l in g:
    print("".join(l))
    
with open('bruh.txt', 'w') as f:
    for l in p:
        for opts in l:
            sopts = "".join(opts)
            # print(f'{sopts:8s}', end="")
            f.write(f'{sopts:8s}')
        # print()
        f.write('\n')

# tc = 0
# for i in range(m):
#     for j in range(n):
#         c = g[i][j] 
#         if c in cost:
#             tc += cost[c] * (1 + i + 1000 * j)
# print(tc)
            
