import numpy as np

N, X = map(int, input().split())
MOD = 998244353
width = 2 * X - 1
masks = np.arange(1 << width)
# dp[j][ビット] ビット b は、数 i - X + 1 + b を使ったこと
dp = np.zeros((N + 2, 1 << width), dtype=np.int64)
dp[0, 0] = 1
for i in range(1, N + 1):
    new = dp.copy()
    for b in range(width):
        if 1 <= i - X + 1 + b <= N:
            free = masks[masks >> b & 1 == 0]
            new[1:, free | 1 << b] += dp[:-1, free]
    # 範囲を 1 つずらす
    new %= MOD
    dp = np.zeros_like(dp)
    dp[:, :1 << (width - 1)] = (new[:, 0::2] + new[:, 1::2]) % MOD
count = dp.sum(axis=1).tolist()
fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
print(sum((-1) ** j * count[j] * fact[N - j] for j in range(N + 1)) % MOD)
