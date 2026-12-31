import sys
from itertools import permutations
input = sys.stdin.readline

N, M, R = map(int, input().split())
towns = [int(x) - 1 for x in input().split()]
INF = 10**9
dist = [[INF] * N for _ in range(N)]
for i in range(N):
    dist[i][i] = 0
for _ in range(M):
    a, b, c = map(int, input().split())
    dist[a - 1][b - 1] = dist[b - 1][a - 1] = c

for k in range(N):
    row_k = dist[k]
    for i in range(N):
        d = dist[i][k]
        # j をまとめて更新: dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])
        dist[i] = [min(x, d + y) for x, y in zip(dist[i], row_k)]

best = INF
for order in permutations(towns):
    total = sum(dist[a][b] for a, b in zip(order, order[1:]))
    best = min(best, total)
print(best)
