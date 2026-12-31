import numpy as np

N, M = map(int, input().split())
A = list(map(int, input().split()))
C = np.array(input().split(), dtype=np.int64)
want = set(map(int, input().split()))
INF = 10**17
dp = np.full(N + 1, INF, dtype=np.int64)
dp[0] = 0
for i in range(1, N + 1):
    # low[j] = min(C_{i-j}, …, C_i)
    low = np.minimum.accumulate(C[:i][::-1])
    buy = dp[:i] + A[i - 1] + low
    if i in want:
        dp[0] = INF
        dp[1:i + 1] = buy
    else:
        dp[1:i + 1] = np.minimum(dp[1:i + 1], buy)
print(dp.min())
