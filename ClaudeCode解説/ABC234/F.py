import numpy as np
from collections import Counter

S = input()
N = len(S)
MOD = 998244353
fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [pow(f, MOD - 2, MOD) for f in fact]

dp = np.zeros(N + 1, dtype=np.int64)  # dp[n] = (方法の数) ÷ n!
dp[0] = 1
for m in Counter(S).values():
    new = dp.copy()
    for k in range(1, m + 1):
        new[k:] = (new[k:] + dp[:-k] * inv[k]) % MOD
    dp = new
print(sum(x * fact[n] for n, x in enumerate(dp.tolist()) if n > 0) % MOD)
