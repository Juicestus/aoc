
def app(a):
    return lambda x: a if x == 0 else int(str(x) + str(a))

def mul(a):
    return lambda x: x*a

def div(a):
    return lambda x: x // a

def repl(a, b):
    return lambda x: int(str(x).replace(str(a), str(b)))

def octal(x):
    return int(oct(x)[2:])
    
def bksp(x):
    k = str(x)[:-1]
    if k == "": return 0
    return int(k) 


    
#test [9] [*9] [/2] [1->9] [oct] [bksp]
# btns = [app(9), mul(9), div(2), repl(1, 9), octal, bksp]

#real [*5] [6] [0->9] [/3] [1->9] [bksp] [oct] [*6] [7]
btns = [mul(5), app(6), repl(0, 9), div(3), repl(1, 9), bksp, octal, mul(6), app(7)]

reach = set()

#part1
# for a in btns:
#     for b in btns:
#         for c in btns:
#             k = c(b(a(0)))
#             reach.add(k)
import sys
sys.setrecursionlimit(20000)
            
#part 2
def apply(x, f):
    global reach
    y = f(x)
    if y > 9999 or y in reach:
        return
    reach.add(y) 
    for g in btns:
        apply(y, g)

 
for g in btns:
    apply(0, g)
    
            
s = 0
for r in sorted(reach):
    s += r
    
print(s)
    

    
    

