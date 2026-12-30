import numpy as np

MOD = 998244353
N, M = map(int, input().split())
C = np.zeros((N + 1, N + 1), dtype=np.int64)
C[:, 0] = 1
for i in range(1, N + 1):
    C[i, 1:] = (C[i - 1, 1:] + C[i - 1, :-1]) % MOD
free = np.array([pow(M, k * (k - 1) // 2, MOD) for k in range(N + 1)], dtype=np.int64)
big = M - np.arange(M)  # t より大きい重みの個数
powers = np.ones((N + 1, M), dtype=np.int64)  # powers[j] = big^j
for j in range(1, N + 1):
    powers[j] = powers[j - 1] * big % MOD
conn = np.zeros((N + 1, M), dtype=np.int64)
cut = np.ones((N + 1, M), dtype=np.int64)  # cut[j] = big^{j(k-j)}
for k in range(1, N + 1):
    # k-1 のときの cut[1..k-1] に big^j を掛けて、k のときの値にする
    cut[1:k] = cut[1:k] * powers[1:k] % MOD
    bad = 0
    if k > 1:
        ways = C[k - 1, :k - 1] * free[k - 1:0:-1] % MOD
        bad = (conn[1:k] * cut[1:k] % MOD * ways[:, None] % MOD).sum(axis=0)
    conn[k] = (free[k] - bad) % MOD
ways = C[N, 1:] * free[N - 1::-1] % MOD
total = int((conn[1:] * cut[1:] % MOD * ways[:, None] % MOD).sum())
print((total - M * int(free[N])) % MOD)
