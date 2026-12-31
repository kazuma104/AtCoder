import numpy as np

N, S = map(int, input().split())
A = list(map(int, input().split()))
MOD = 998244353

dp = np.zeros(S + 1, dtype=np.int64)
dp[0] = 1
for a in A:
    new = 2 * dp
    if a <= S:
        new[a:] += dp[:-a]
    dp = new % MOD
print(int(dp[S]))
