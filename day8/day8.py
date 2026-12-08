
#part1
def f(seed, start, length):
    g = seed
    i = 0
    while len(g) <= start + length:
        seglen = i+1
        seg = g[i:i+seglen]
        # print(seg)
        g += seg[::-1]
        i += 1
    # return g
    return g[start-1:start-1+length]
    
#part2 
def f2(seed, start, length):
    start += 100000000000000
    def c(i):
        l = len(seed)
        if i <= l:
            return seed[i-1]
        n = 1
        while l + n * (n+1) // 2 < i:
            n += 1
        j = i - (l + (n-1) * n // 2) - 1
        return c(2*n-1-j)
    g = ""
    for i in range(length):
        g += c(start+i)
    return g


# ok = "abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc"

# Seed: abcde
# Password start: 60
# Password length: 8
# g = f2("abcde", 60, 8)
# # ok = "dceacbed"
# ok = "edebcaac"
# print(g)
# print(ok)
# print(g == ok)

# Seed: bvprqkfh
# Password start: 1316
# Password length: 16
print(f2("bvprqkfh", 1316, 16))

