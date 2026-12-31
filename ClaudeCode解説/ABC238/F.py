import numpy as np

N, K = map(int, input().split())
P = list(map(int, input().split()))
Q = list(map(int, input().split()))
MOD = 998244353
# dp[人数][最小]。最小 N+1 は「まだ全員選んでいる」
dp = np.zeros((K + 1, N + 2), dtype=np.int64)
dp[0, N + 1] = 1
for _, q in sorted(zip(P, Q)):
    new = np.zeros_like(dp)
    new[1:, q + 1:] = dp[:-1, q + 1:]  # 選ぶ
    new[:, :q] += dp[:, :q]  # 選ばない（最小は変わらない）
    new[:, q] += dp[:, q:].sum(axis=1)  # 選ばない（最小が q になる）
    dp = new % MOD
print(int(dp[K].sum() % MOD))
