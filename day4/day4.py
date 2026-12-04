

    
def checkk(bc, k):
    d = {}
    for i, c in enumerate(bc):
        m = i % k
        if c != '?':
            if m in d:
                if c != d[m]:
                    return False
            else:
                d[m] = c
    return True 
   
def checkbc(bc):
    for k in range(1, len(bc)+1):
        if checkk(bc, k):
            return k
    return -1
        
# checkbc("o??v???y") # 5
# checkbc("??b?????") # 1
# checkbc("????????") # 1
# print(checkbc("gb"))

# part 1
# t = 0
# for l in open('real.input.txt', 'r'):
#     k = checkbc(l.strip())
#     t += k
#     # if k == -1:
#     #     print(l.strip())
#     #     break
# print(t)

# part 2
bc = open('real.input.txt', 'r').read().replace('\n', '')
print(checkbc(bc))