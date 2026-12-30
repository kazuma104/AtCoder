import sys
from bisect import bisect_left
input = sys.stdin.readline

N = int(input())
P = [0, 0] + list(map(int, input().split()))
size = [1] * (N + 1)
for v in range(N, 1, -1):
    size[P[v]] += size[v]

start = [0] * (N + 1)
used = [1] * (N + 1)  # その頂点の部分木で、次に使える番号
depth = [0] * (N + 1)
for v in range(2, N + 1):
    p = P[v]
    start[v] = start[p] + used[p]
    used[p] += size[v]
    depth[v] = depth[p] + 1

numbers = [[] for _ in range(N)]
for v in range(1, N + 1):
    numbers[depth[v]].append(start[v])
for row in numbers:
    row.sort()

for _ in range(int(input())):
    u, d = map(int, input().split())
    row = numbers[d]
    print(bisect_left(row, start[u] + size[u]) - bisect_left(row, start[u]))
