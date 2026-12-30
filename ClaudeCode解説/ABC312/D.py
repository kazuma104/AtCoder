import numpy as np

S = input()
MOD = 998244353
n = len(S)
dp = np.zeros(n + 2, dtype=np.int64)
dp[0] = 1
for c in S:
    new = np.zeros(n + 2, dtype=np.int64)
    if c != ")":
        new[1:] += dp[:-1]
    if c != "(":
        new[:-1] += dp[1:]
    dp = new % MOD
print(int(dp[0]))
