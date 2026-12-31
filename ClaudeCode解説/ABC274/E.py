import numpy as np

N, M = map(int, input().split())
P = np.array([list(map(int, input().split())) for _ in range(N + M)], dtype=float)
K = N + M
start = np.hypot(P[:, 0], P[:, 1])  # 原点からの距離
D = np.hypot(P[:, None, 0] - P[:, 0], P[:, None, 1] - P[:, 1])

masks = np.arange(1 << K)
size = sum((masks >> i) & 1 for i in range(K))
boxes = sum(((masks >> i) & 1 for i in range(N, K)), masks * 0)
speed = 2.0 ** boxes

dp = np.full((1 << K, K), 1e18)
for i in range(K):
    dp[1 << i, i] = start[i]
for c in range(1, K):
    m = masks[size == c]
    # best[集合][次の場所]
    best = (dp[m][:, :, None] + D[None] / speed[m][:, None, None]).min(axis=1)
    for j in range(K):
        ok = (m >> j) & 1 == 0
        dp[m[ok] | 1 << j, j] = best[ok, j]
towns = (1 << N) - 1
m = masks[(masks & towns) == towns]
print(float((dp[m] + start / speed[m][:, None]).min()))
