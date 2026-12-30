import numpy as np

N = int(input())
P = list(map(int, input().split()))
dp = np.full(N + 1, -1e18)
dp[0] = 0
for p in P:
    dp[1:] = np.maximum(dp[1:], dp[:-1] * 0.9 + p)
k = np.arange(1, N + 1)
bottom = np.cumsum(0.9 ** (k - 1))
print(f"{(dp[1:] / bottom - 1200 / np.sqrt(k)).max():.15f}")
