


# raw = """
# #...#
# .....
# .....
# .....
# #...#
# """

raw = """
#..#
.##.
.##.
#..#
"""


raw = """
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..
"""


raw = open('real.input.txt', 'r').read()

grid = [[c for c in row] for row in raw.strip().split('\n')]

# print(len(grid), len(grid[0]))
N = len(grid)
cnt = 0
#part 1
# for r in range(N):
#     for c in range(N): 
#         if grid[r][c] == '#':
#             for i in range(1, N-max(r, c)):
#                 if grid[r][c+i] == '#' and grid[r+i][c] == '#' and grid[r+i][c+i] == '#':
#                     cnt += 1
            
#part 2
trees = set()
for r in range(N):
    for c in range(N):   
        if grid[r][c] == '#':
            trees.add((r,c))
            
# print(trees)
           
squares = set()
for a in trees:
    for b in trees:
        if a != b:
            rise = a[0] - b[0]
            run = a[1] - b[1]
            # rise/run ---> -run/rise
            c = (a[0] - run, a[1] + rise)
            d = (b[0] - run, b[1] + rise)
            if c in trees and d in trees:
                # cnt += 1
                square = tuple(sorted([a, b, c, d]))
                squares.add(square)
        
# print(squares)
                

# print(cnt)
print(len(squares))
    
