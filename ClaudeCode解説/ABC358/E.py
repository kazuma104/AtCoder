import numpy as np

K = int(input())
C = list(map(int, input().split()))
MOD = 998244353
# comb[c][n] = C(n, c)
comb = np.zeros((K + 1, K + 1), dtype=np.int64)
comb[0, :] = 1
for n in range(1, K + 1):
    comb[1:, n] = (comb[1:, n - 1] + comb[:-1, n - 1]) % MOD
dp = np.zeros(K + 1, dtype=np.int64)
dp[0] = 1
for limit in C:
    new = np.zeros(K + 1, dtype=np.int64)
    for c in range(min(limit, K) + 1):
        new[c:] += dp[:K + 1 - c] * comb[c, c:] % MOD
    dp = new % MOD
print(int(dp[1:].sum()) % MOD)
