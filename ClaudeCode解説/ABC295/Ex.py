import numpy as np

N, M = map(int, input().split())
MOD = 998244353
# dp[行のビット][列のビット]
dp = np.zeros((2, 1 << M), dtype=np.int64)
dp[1, -1] = 1  # 最初は、どの列も「全部 1」
for _ in range(N):
    X = input()
    # 新しい行: 行のビットを 1 にする
    dp[1] = (dp[0] + dp[1]) % MOD
    dp[0] = 0
    for j, c in enumerate(X):
        t = dp.reshape(2, -1, 2, 1 << j)  # 3 番目が列 j のビット
        new = np.zeros_like(t)
        if c != "1":  # 0 にする
            new[0, :, 0] += t.sum(axis=2).sum(axis=0)
        if c != "0":  # 1 にする
            new[1] += t[1]
            new[0, :, 1] += t[0, :, 1]
        dp = (new % MOD).reshape(2, -1)
print(int(dp.sum() % MOD))
