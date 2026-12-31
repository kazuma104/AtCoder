import numpy as np

N, M = map(int, input().split())
MOD = 998244353
k = np.arange(N + 1, dtype=np.int64)
dp = np.zeros(N + 1, dtype=np.int64)
dp[0] = 1
for i in range(N):
    c = i // M  # 余りが同じ人が、前に何人いるか
    new = dp * np.maximum(k - c, 0)
    new[1:] += dp[:-1]
    dp = new % MOD
print("\n".join(map(str, dp[1:].tolist())))
