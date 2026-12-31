import numpy as np

N, M, K = map(int, input().split())
MOD = 998244353
U, V = [], []
for _ in range(M):
    u, v = map(int, input().split())
    U += [u - 1, v - 1]  # 両方の向き
    V += [v - 1, u - 1]
U = np.array(U, dtype=np.int64)
V = np.array(V, dtype=np.int64)

dp = np.zeros(N, dtype=np.int64)
dp[0] = 1
for _ in range(K):
    broken = np.bincount(V, weights=dp[U], minlength=N).astype(np.int64)
    dp = (dp.sum() - dp - broken) % MOD
print(int(dp[0]))
