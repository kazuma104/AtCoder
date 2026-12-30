import sys
import numpy as np
input = sys.stdin.readline

N, M = map(int, input().split())
INF = 10**12
dist = np.full((N, N), INF, dtype=np.int64)  # 家1(添字0)は使わない
first = np.full(N, INF, dtype=np.int64)  # 家1からの直接の道
for i in range(N):
    dist[i, i] = 0
for _ in range(M):
    u, v, l = map(int, input().split())
    if u == 1:
        first[v - 1] = l
    else:
        dist[u - 1, v - 1] = dist[v - 1, u - 1] = l

for k in range(1, N):
    dist = np.minimum(dist, dist[:, k:k + 1] + dist[k:k + 1, :])

# total[u][v] = 1 → u → v → 1
total = dist + first[:, None] + first[None, :]
for i in range(N):
    total[i, i] = INF  # 同じ道の往復は禁止
ans = int(total.min())
print(ans if ans < INF else -1)
