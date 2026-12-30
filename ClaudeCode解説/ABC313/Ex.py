import numpy as np

N = int(input())
A = sorted(map(int, input().split()))
B = np.array(sorted(map(int, input().split())), dtype=np.int64)
MOD = 998244353
j = np.arange(N + 2)
dp = np.zeros(N + 2, dtype=np.int64)  # dp[かたまりの数]
dp[0] = 1
for i, a in enumerate(A):  # i 人置いてある
    # 前の個数は i + j。B[i + j] > a なら新しい c を作れる
    ok = np.zeros(N + 2, dtype=np.int64)
    m = N + 1 - i
    ok[:m] = B[i:] > a
    free = dp * ok
    new = 2 * j * free % MOD
    new[1:] += free[:-1] * (j[:-1] + 1) % MOD
    new[:-1] += dp[1:] * (j[1:] - 1) % MOD
    dp = new % MOD
print(int(dp[1]))
