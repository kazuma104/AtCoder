import sys
from collections import Counter
from itertools import permutations
input = sys.stdin.readline

N, C = map(int, input().split())
D = [list(map(int, input().split())) for _ in range(C)]

groups = [Counter() for _ in range(3)]
for i in range(N):
    for j, color in enumerate(map(int, input().split())):
        groups[(i + j) % 3][color - 1] += 1

# cost[g][y] = グループ g を全部、色 y に塗る費用
cost = [
    [sum(count * D[x][y] for x, count in g.items()) for y in range(C)]
    for g in groups
]

print(min(
    cost[0][a] + cost[1][b] + cost[2][c]
    for a, b, c in permutations(range(C), 3)
))
