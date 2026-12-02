
# chose which one to use:
# fn = 'test'         
fn = 'real'     

k = {}
for i, c in enumerate('roygbv'):
    k[c] = i
    
def rd(cur, new):
    icur = k[cur] 
    inew = k[new]
    # print('--', cur, new)
    # print('--', icur, inew)
    if icur >= inew:
        return (6 - icur) + inew
    else:
        return inew - icur

d = 0
with open(fn + '.input.txt', 'r') as f:
    prog = f.read().strip()
    # prog = "roygbvroygbvroygbv" #testfast
    cur = 'r'
    #part 1
    # for new in prog:
    #     t = rd(cur, new)
    #     d += t
    #     # print(t, d)
    #     cur = new
    
    # part 2
    freq = {}
    for c in 'roygbv':
        freq[c] = prog.count(c)
    for i, c in enumerate(prog):
        opts = [(k, rd(cur, k)) for k, v in freq.items() if v > 0]
        new, t = max(opts, key=lambda x: x[1])
        d += t
        freq[new] -= 1
        cur = new
        
print(d) 
        
        

    
   
