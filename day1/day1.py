import heapq

freq = {}
with open('real.input.txt', 'r') as f:
    for l in f.readlines():
        n = int(l)
        freq[n] = freq.get(n, 0) + 1
    
# part 1
# k = heapq.nlargest(3, freq.items(), key=lambda x: x[1])
# part 2
k = heapq.nsmallest(3, freq.items(), key=lambda x: x[1])
print(k)
print(k[0][0] * k[1][0] * k[2][0])
    
