import numpy as np

N, K = map(int, input().split())
A = list(map(int, input().split()))
MOD = 998244353

poly = np.zeros(N + 1, dtype=np.int64)
poly[0] = 1
for a in A:  # (a + x) を掛ける
    new = poly * (a % MOD) % MOD
    new[1:] += poly[:-1]
    poly = new % MOD

inv_n = pow(N, MOD - 2, MOD)
ans = 0
ways = 1  # K(K-1)...(K-m+1) / N^m
for m, c in enumerate(poly.tolist()):
    ans += c * ways
    ways = ways * (K - m) % MOD * inv_n % MOD
print(ans % MOD)
