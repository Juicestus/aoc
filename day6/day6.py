
adj = {}

for l in open("real.input.txt"):
    a, r = l.strip().split("-")
    for b in r.split(","):
        if a not in adj:
            adj[a] = set()
        if b not in adj:
            adj[b] = set()
        adj[a].add(b)
        adj[b].add(a)

rem = set(adj.keys())
while len(rem) > 1:
    ring = set()
    for l in rem:
        if len(adj[l] & rem) < 4:
            ring.add(l)
    rem -= ring
print(rem)



