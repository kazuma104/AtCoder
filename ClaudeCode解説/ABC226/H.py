import numpy as np

N, K = map(int, input().split())
X = [tuple(map(int, input().split())) for _ in range(N)]
MOD = 998244353
inv = [0] + [pow(i, MOD - 2, MOD) for i in range(1, 102)]

ans = 0
for t in range(100):
    # dp[i][j] = 上に i 個、中に j 個ある確率
    dp = np.zeros((N + 2, N + 2), dtype=np.int64)
    dp[0, 0] = 1
    for L, R in X:
        p = inv[R - L]
        inside = p if L <= t < R else 0
        above = min(R - L, max(0, R - t - 1)) * p % MOD
        below = min(R - L, max(0, t - L)) * p % MOD
        new = dp * below % MOD
        new[1:] += dp[:-1] * above % MOD
        new[:, 1:] += dp[:, :-1] * inside % MOD
        dp = new % MOD
    for i in range(K):
        for j in range(K - i, N - i + 1):
            m = K - i  # 中で、大きい方から m 番目
            value = t + 1 - m * inv[j + 1]
            ans += int(dp[i, j]) * value
print(ans % MOD)
