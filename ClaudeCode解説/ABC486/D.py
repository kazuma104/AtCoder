import sys
import numpy as np

data = list(map(int, sys.stdin.read().split()))
N = data[0]
INF = 1 << 60
dp = np.full(N + 2, INF, dtype=np.int64)
dp[1] = 0
for i in range(N):
    level, power = data[2 * i + 1], data[2 * i + 2]
    if level > N:
        continue
    if i < N - 1:
        dp[level + 1:] = np.minimum(dp[level + 1:], dp[level:-1] + power)
best = int(dp[level:].min()) if level <= N else INF
print(best + power if best < INF else -1)
