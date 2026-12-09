r = open('real.input.txt', 'r').read()
g = [list(l.strip()) for l in r.strip().split('\n')]
m, n = len(g), len(g[0])

def G(i, j):
    if i >= m or i < 0: return '#'
    if j >= n or j < 0: return '#'
    return g[i][j]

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


while True:
    solved = 0
    for i in range(m):
        for j in range(n):
            if G(i, j) != '.':
                continue
            
            above = G(i-1, j)
            below = G(i+1, j)
            right = G(i, j+1)
            left = G(i, j-1)
            
            key = "" #todo: make set
            if above in ['F', '7', '|']:
                key += "a"
            if below in ['L', 'J', '|']:
                key += "b"
            if right in ['7', 'J', '-']:
                key += "r"
            if left in ['F', 'L', '-']:
                key += "l"
            
            ok = set(list(key))
            if above == '.': ok.add('a')
            if below == '.': ok.add('b')
            if right == '.': ok.add('r')
            if left == '.': ok.add('l')
            
            if len(ok) == 2: 
                key = "".join(list(ok))
            
            key = "".join(sorted(key))
            if key in traces:
                g[i][j] = traces[key]
                solved += 1
    if solved == 0:
        break 
            
            
#printb 
for l in g:
    print("".join(l))

tc = 0
for i in range(m):
    for j in range(n):
        c = g[i][j] 
        if c in cost:
            tc += cost[c] * (1 + i + 1000 * j)
print(tc)
            
