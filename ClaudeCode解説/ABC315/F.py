import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=float)
N = int(data[0])
X, Y = data[1::2], data[2::2]
LIMIT = min(30, N - 1)
# dist[k][i] = i - 1 - k から i への距離
dist = [None] * LIMIT
for k in range(LIMIT):
    dist[k] = np.hypot(X[k + 1:] - X[:-k - 1], Y[k + 1:] - Y[:-k - 1])
D = np.concatenate([[0], np.cumsum(dist[0])])
dp = []
ans = float("inf")
for c in range(LIMIT):
    best = np.full(N, np.inf)
    if c == 0:
        best[0] = 0
    for k in range(1, c + 1):
        best[k + 1:] = np.minimum(best[k + 1:], dp[c - k][:-k - 1] + dist[k])
    best = np.minimum.accumulate(best - D) + D
    dp.append(best)
    ans = min(ans, best[-1] + (2 ** (c - 1) if c > 0 else 0))
print(f"{ans:.15f}")
