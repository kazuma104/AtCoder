import numpy as np
from collections import Counter

N, K = map(int, input().split())
A = list(map(int, input().split()))
MOD = 998244353
SIZE = 1 << 16

F = np.zeros(SIZE, dtype=np.int64)
F[A] = 1
width = 1
while width < SIZE:  # アダマール変換
    block = F.reshape(-1, 2, width)
    F = np.stack([block[:, 0] + block[:, 1], block[:, 0] - block[:, 1]], axis=1).reshape(-1)
    width *= 2


def series(x):
    # x + x^2 + ... + x^N
    if x == 1:
        return N
    return x * (pow(x, N, MOD) - 1) * pow(x - 1, MOD - 2, MOD) % MOD


zero = sum(series(x) * c for x, c in Counter(F.tolist()).items())
zero = zero * pow(SIZE, MOD - 2, MOD)
print((series(K) - zero) % MOD)
