import numpy as np

N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
cost = np.array([
    [abs(p - a) + abs(q - b) + max(0, r - c) for p, q, r in P]
    for a, b, c in P
], dtype=np.int64)

INF = 10**15
dp = np.full((1 << N, N), INF, dtype=np.int64)
for v in range(1, N):
    dp[1 << v, v] = cost[0, v]  # 都市 1（番号 0）から出発

masks = np.arange(1 << N)
size = sum((masks >> v) & 1 for v in range(N))  # 訪れた都市の数
for k in range(2, N + 1):
    group = masks[size == k]
    for v in range(N):
        s = group[(group >> v) & 1 == 1]  # v を含む集合
        # v の直前にいた都市を全部くらべる
        dp[s, v] = (dp[s ^ (1 << v)] + cost[:, v]).min(axis=1)
print(int(dp[-1, 0]))
