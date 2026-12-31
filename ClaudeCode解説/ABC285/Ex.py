import numpy as np

MOD = 10**9 + 7
N, K = map(int, input().split())
E = np.array(input().split(), dtype=np.int64)
top = int(E.max())

# j = 0 のとき: C(e + N - 1, e)
inv = [0, 1]
for i in range(2, max(top, N) + 1):
    inv.append(MOD - MOD // i * inv[MOD % i] % MOD)
coefficient = [1]
for e in range(1, top + 1):
    coefficient.append(coefficient[-1] * (N + e - 1) % MOD * inv[e] % MOD)
g = np.array(coefficient, dtype=np.int64)
sign = np.where(np.arange(top + 1) % 2 == 0, 1, -1)

ans = 0
choose = 1  # (-1)^j C(N, j)
for j in range(N + 1):
    product = g[E]
    while len(product) > 1:  # 半分ずつ組にして掛ける
        half = len(product) // 2
        rest = product[2 * half:]
        product = product[:half] * product[half:2 * half] % MOD
        if len(rest):
            product[0] = product[0] * rest[0] % MOD
    ans += choose * int(product[0])
    if j < N:
        choose = -choose * (N - j) % MOD * inv[j + 1] % MOD
        g = np.cumsum(g * sign) % MOD * sign % MOD  # (1 + x) で割る
print(ans % MOD)
