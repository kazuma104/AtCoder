import numpy as np

N = int(input())
A = list(map(int, input().split()))
q, r = divmod(sum(A), N)
INF = 10**17
dp = np.full(r + 1, INF, dtype=np.int64)
dp[0] = 0
used = np.arange(r + 1)
total = 0
for i, a in enumerate(A, 1):
    total += a
    dp[1:] = np.minimum(dp[1:], dp[:-1])
    dp += abs(total - i * q - used)
print(dp[r])
