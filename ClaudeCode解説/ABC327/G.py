import numpy as np

N, M = map(int, input().split())
MOD = 998244353
E = N * N // 4
C = [[0] * (E + 1) for _ in range(E + 1)]
for i in range(E + 1):
    C[i][0] = 1
    for j in range(1, i + 1):
        C[i][j] = (C[i - 1][j - 1] + C[i - 1][j]) % MOD
C_table = np.array(C, dtype=np.int64)


def comb(n, k):
    return C[n][k] if n <= E else (1 if k in (0, n) else n)


def multiply(f, g):  # 辺の数についての掛け算
    h = np.zeros(E + 1, dtype=np.int64)
    for i in np.flatnonzero(f).tolist():
        h[i:] = (h[i:] + int(f[i]) * g[:E + 1 - i]) % MOD
    return h


f = [np.zeros(E + 1, dtype=np.int64)]
f[0][0] = 1
half = (MOD + 1) // 2
for n in range(1, N + 1):
    g = np.zeros(E + 1, dtype=np.int64)
    for a in range(n + 1):
        g = (g + comb(n, a) * C_table[a * (n - a)]) % MOD
    for i in range(1, n):
        g = (g - comb(n, i) * multiply(f[i], f[n - i])) % MOD
    f.append(g * half % MOD)
power = [pow(j, M, MOD) for j in range(E + 1)]
ans = 0
for k in range(1, E + 1):
    ways = sum((-1) ** (k - j) * C[k][j] * power[j] for j in range(k + 1))
    ans += int(f[N][k]) * ways
print(ans * pow(2, M, MOD) % MOD)
