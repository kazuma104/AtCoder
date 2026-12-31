import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M = int(data[0]), int(data[1])
A = data[2:2 + N]
B = data[2 + N:2 + N + M]
C = data[2 + N + M:].reshape(N, M)
MOD = 998244353
FULL = 1 << N


def cumulative_product(a):
    # 累積の積（正方形に並べて計算）
    size = int(len(a)**0.5) + 1
    b = np.ones(size * size, dtype=np.int64)
    b[:len(a)] = a
    b = b.reshape(size, size)
    for i in range(1, size):
        b[:, i] = b[:, i] * b[:, i - 1] % MOD
    for i in range(1, size):
        b[i] = b[i] * b[i - 1, -1] % MOD
    return b.reshape(-1)[:len(a)]


masks = (C << np.arange(N)[:, None]).sum(axis=0)  # 会社ごとの、受け取れる種類
need = np.bincount(masks, weights=B, minlength=FULL).astype(np.int64)
total = np.zeros(FULL, dtype=np.int64)
for i in range(N):
    shape = (-1, 2, 1 << i)
    need.reshape(shape)[:, 1] += need.reshape(shape)[:, 0]  # 含まれる集合の合計
    total.reshape(shape)[:, 1] += A[i]

INF = 10**15
spare = np.where(need > 0, total - need, INF)
least = int(spare.min())
X = least + 1
if X <= 0:
    print(0, 1)
else:
    ok = spare == least  # ぎりぎりの集合
    top = int(total[-1])
    n = np.arange(top + 1, dtype=np.int64)
    fact = cumulative_product(np.maximum(n, 1))
    last = pow(int(fact[-1]), MOD - 2, MOD)
    down = n[::-1].copy()
    first = np.concatenate([[last], down[:-1]])
    inverse = cumulative_product(first)[::-1]  # 階乗の逆数

    # C(total, X)
    rest = np.maximum(total - X, 0)
    ways = fact[total] * inverse[rest] % MOD * int(inverse[X]) % MOD
    ways[total < X] = 0
    for i in range(N):
        shape = (-1, 2, 1 << i)
        w = ways.reshape(shape)
        w[:, 1] = (w[:, 1] - w[:, 0]) % MOD  # ちょうどその種類を全部使う
        o = ok.reshape(shape)
        o[:, 0] |= o[:, 1]  # 含む集合に、ぎりぎりのものがあるか
    print(X, int(ways[ok].sum() % MOD))
