import numpy as np

N, M, K = map(int, input().split())
MOD = 998244353
dp = np.ones(M, dtype=np.int64)
for _ in range(N - 1):
    if K == 0:
        dp = np.full(M, dp.sum() % MOD)
        continue
    total = np.concatenate([[0], np.cumsum(dp)])  # total[i] = 最初の i 個の合計
    new = np.zeros(M, dtype=np.int64)
    new[K:] += total[1:M - K + 1]  # 小さい側
    new[:M - K] += total[M] - total[K:M]  # 大きい側
    dp = new % MOD
print(int(dp.sum() % MOD))
