import numpy as np

N, M, L = map(int, input().split())
MOD = 10**9 + 7

comb = [[1] * (N + 1) for _ in range(N + 1)]
for i in range(1, N + 1):
    for j in range(1, i):
        comb[i][j] = (comb[i - 1][j - 1] + comb[i - 1][j]) % MOD

path = [0, 1]  # k 個の頂点で道を作る方法の数
factorial = 1
cycle = [0, 0]
for k in range(2, N + 1):
    # この時点の factorial は (k-1)!
    half = factorial * pow(2, MOD - 2, MOD) % MOD
    cycle.append(half if k >= 3 else 1)
    path.append(half * k % MOD)
    factorial = factorial * k % MOD


def count(limit):
    # 成分の大きさが全部 limit 以下のグラフの数
    dp = np.zeros((N + 1, M + 1), dtype=np.int64)
    dp[0, 0] = 1
    for n in range(1, N + 1):
        for k in range(1, min(n, limit) + 1):
            c = comb[n - 1][k - 1]
            before = dp[n - k]
            if k - 1 <= M:
                dp[n, k - 1:] += before[:M + 2 - k] * (c * path[k] % MOD) % MOD
            if k >= 2 and k <= M:
                dp[n, k:] += before[:M + 1 - k] * (c * cycle[k] % MOD) % MOD
        dp[n] %= MOD
    return int(dp[N, M])


print((count(L) - count(L - 1)) % MOD)
