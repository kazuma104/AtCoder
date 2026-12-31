import sys
import numpy as np
input = sys.stdin.readline

INF = 10**15


def warshall_floyd(d):
    for k in range(len(d)):
        # k を経由する道と比べる
        d = np.minimum(d, d[:, k:k + 1] + d[k:k + 1, :])
    return d


N, M, L = map(int, input().split())
dist = np.full((N, N), INF, dtype=np.int64)
for _ in range(M):
    a, b, c = map(int, input().split())
    dist[a - 1, b - 1] = dist[b - 1, a - 1] = c
np.fill_diagonal(dist, 0)
dist = warshall_floyd(dist)

tank = np.where(dist <= L, 1, INF)  # 満タン1回で行ける所を結ぶ
np.fill_diagonal(tank, 0)
tank = warshall_floyd(tank).tolist()

for _ in range(int(input())):
    s, t = map(int, input().split())
    count = tank[s - 1][t - 1]
    print(count - 1 if count < INF else -1)
