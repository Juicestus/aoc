# import all the things https://github.com/flocto/AdventOfCode/blob/main/2026/python/day3.py
import math
import itertools
from functools import reduce, cache
from collections import Counter, defaultdict, deque
import bisect
import re
from heapq import heapify, heappush, heappop
# from tqdm import tqdm

prod = 1
for I, r in enumerate(open('real.input.txt','r').read().split('\n\n')):
    # if I > 0: continue
    # print('reg',I)
    
    g = [list(l.strip()) for l in r.strip().split('\n')]
    m, n = len(g), len(g[0])

    def G(i, j):
        if i >= m or i < 0: return '#'
        if j >= n or j < 0: return '#'
        return g[i][j]
    
    robots, shelts = set(), set()
    for i in range(m):
        for j in range(n):
            c = G(i, j)
            if c == '@': robots.add((i, j))
            if c == 'S': shelts.add((i, j))
 
    def bfs(rpos):#toshetl
        dist = {rpos: 0}
        q = deque([rpos])
        while q:
            i, j = q.popleft()
            for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                npos = (i+dx, j+dy)
                if G(*npos) != '#':
                    if npos not in dist:
                        dist[npos] = dist[(i, j)] + 1
                        q.append(npos)
        return dist 
    
    robots = sorted(list(robots))
    D = {}
    for rpos in robots:
        # print('robot', rpos)
        d = bfs(rpos) 
        D[rpos] = {}
        for spos in shelts:
            ds = d.get(spos, math.inf)
            # print('shelt', spos, ds)
            D[rpos][spos] = ds
                
    dp = {}
    def solve(ri, remshelts):
        call = (ri, remshelts)
        if call in dp:
            return dp[call]
        best = 10**9
        if ri == len(robots):
            return 0
        for spos in remshelts:
            s = D[robots[ri]][spos] + solve(ri+1, remshelts-{spos})
            best = min(best, s)
        dp[call] = best
        return best
            
    best = solve(0, frozenset(shelts)) 
    print(I, best)
    prod *= best
print(prod) 
            