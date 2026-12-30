import numpy as np

K, N = map(int, input().split())
X = list(map(int, input().split()))
MOD = 998244353

# C(N, r)
comb = [1]
for r in range(1, N + 1):
    comb.append(comb[-1] * (N - r + 1) % MOD * pow(r, MOD - 2, MOD) % MOD)

FULL = 1 << K
without = []  # ロボット i を含まない集合
sign = []  # i を加えるときの符号
for i in range(K):
    sets = [s for s in range(FULL) if not s >> i & 1]
    without.append(np.array(sets))
    sign.append(np.array([(-1)**bin(s >> i).count("1") for s in sets]))

dp = np.zeros(FULL, dtype=np.int64)
dp[0] = 1
for y in range(X[0], X[-1] + N + 1):
    new = dp.copy()
    for i in range(K):
        if 0 <= y - X[i] <= N:
            s = without[i]
            new[s | 1 << i] += dp[s] * comb[y - X[i]] % MOD * sign[i]
    dp = new % MOD
print(int(dp[-1]) * pow(pow(2, N * K, MOD), MOD - 2, MOD) % MOD)
