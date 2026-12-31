import sys
import numpy as np

data = list(map(int, sys.stdin.read().split()))
N, H = data[0], data[1]
X = [0] + data[2:2 + N]
stations = data[2 + N:]
INF = 10**12
dp = np.full((H + 1, H + 1), INF, dtype=np.int64)
dp[H, :] = 0
for i in range(1, N + 1):
    d = X[i] - X[i - 1]
    now = np.full((H + 1, H + 1), INF, dtype=np.int64)
    if d <= H:
        now[:H + 1 - d, d:] = dp[d:, :H + 1 - d]
    if i == N:
        best = int(np.diagonal(now).min())
        print(best if best < INF else -1)
        break
    p, f = stations[2 * i - 2], stations[2 * i - 1]
    dp = now.copy()  # 使わない
    # 行きに使う
    dp[f:H + 1] = np.minimum(dp[f:H + 1], now[:H + 1 - f] + p)
    dp[H] = np.minimum(dp[H], now[H - f:].min(axis=0) + p)
    # 帰りに使う
    dp[:, :H + 1 - f] = np.minimum(dp[:, :H + 1 - f], now[:, f:] + p)
    dp[:, H - f:] = np.minimum(dp[:, H - f:], now[:, H:] + p)
