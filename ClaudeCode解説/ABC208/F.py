import numpy as np

N, M, K = map(int, input().split())
MOD = 10**9 + 7


def cumulative_product(a):
    # 累積の積。正方形に並べて、横→縦の順に掛ける
    size = int(len(a)**0.5) + 1
    b = np.ones(size * size, dtype=np.int64)
    b[:len(a)] = a
    b = b.reshape(size, size)
    for i in range(1, size):
        b[:, i] = b[:, i] * b[:, i - 1] % MOD
    for i in range(1, size):
        b[i] = b[i] * b[i - 1, -1] % MOD
    return b.reshape(-1)[:len(a)]


D = K + M
n = np.arange(D + 1, dtype=np.int64)

# n^K（繰り返し2乗法）
f = np.ones(D + 1, dtype=np.int64)
base = n.copy()
k = K
while k > 0:
    if k % 2 == 1:
        f = f * base % MOD
    base = base * base % MOD
    k //= 2
for _ in range(M):  # 累積和を M 回
    f = np.cumsum(f) % MOD

if N <= D:
    print(int(f[N]))
else:
    # 階乗の逆数
    top = int(cumulative_product(np.maximum(n, 1))[-1])
    down = n[::-1].copy()  # D, D-1, ..., 0
    down[-1] = 1
    first = np.concatenate([[pow(top, MOD - 2, MOD)], down[:-1]])
    inverse = cumulative_product(first)[::-1]  # inverse[i] = 1 / i!

    x = (N % MOD - n) % MOD
    before = np.concatenate([[1], cumulative_product(x)[:-1]])  # i より前の積
    after = np.concatenate([[1], cumulative_product(x[::-1])[:-1]])[::-1]  # i より後の積
    terms = f * before % MOD * after % MOD * inverse % MOD * inverse[::-1] % MOD
    sign = np.where((D - n) % 2 == 0, 1, -1)
    print(int((terms * sign).sum() % MOD))
