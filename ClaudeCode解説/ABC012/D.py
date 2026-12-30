import sys
import numpy as np
input = sys.stdin.readline

N, M = map(int, input().split())
INF = 10**9
dist = np.full((N, N), INF, dtype=np.int64)
for i in range(N):
    dist[i, i] = 0
for _ in range(M):
    a, b, t = map(int, input().split())
    dist[a - 1, b - 1] = dist[b - 1, a - 1] = t

for k in range(N):
    # i → k → j と行く時間を、全部の (i, j) でまとめて計算
    dist = np.minimum(dist, dist[:, k:k + 1] + dist[k:k + 1, :])

print(dist.max(axis=1).min())
