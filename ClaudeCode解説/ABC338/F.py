import sys
import numpy as np

data = list(map(int, sys.stdin.buffer.read().split()))
N, M = data[0], data[1]
INF = 10**9
dist = np.full((N, N), INF, dtype=np.int32)
for i in range(N):
    dist[i, i] = 0
for i in range(2, 2 + 3 * M, 3):
    dist[data[i] - 1, data[i + 1] - 1] = data[i + 2]
for k in range(N):
    new = dist[:, k:k + 1] + dist[k:k + 1, :]
    # 行けないところを通るものは、行けないままにする
    new[(dist[:, k] >= INF // 2), :] = INF
    new[:, (dist[k, :] >= INF // 2)] = INF
    dist = np.minimum(dist, new)

full = 1 << N
LIMIT = INF // 2
# dp[v][S]。S を小さい個数の順にまとめて計算する
size = np.zeros(full, dtype=np.int8)
for i in range(N):
    size[1 << i:2 << i] = size[:1 << i] + 1
order = np.argsort(size, kind="stable")
border = np.searchsorted(size[order], np.arange(N + 2))
dp = np.full((full, N), INF, dtype=np.int32)
for v in range(N):
    dp[1 << v, v] = 0
for k in range(1, N):
    S = order[border[k]:border[k + 1]]
    now = dp[S]
    for u in range(N):
        ok = (S >> u & 1) == 0
        source = now[ok]
        best = (np.minimum(source, LIMIT) + dist[:, u]).min(axis=1)
        best[best >= LIMIT // 2] = INF
        dp[S[ok] | 1 << u, u] = best
ans = int(dp[full - 1].min())
print(ans if ans < LIMIT // 2 else "No")
