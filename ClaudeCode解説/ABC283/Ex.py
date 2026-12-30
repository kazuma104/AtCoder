import sys
import numpy as np


def floor_sum(n, m, a, b):  # Σ_{i=0}^{n-1} (a*i + b) // m を、配列のまま計算
    total = np.zeros(len(n), dtype=np.int64)
    alive = np.arange(len(n))
    while len(alive):
        part = n * (n - 1) // 2 * (a // m) + n * (b // m)
        a, b = a % m, b % m
        y = a * n + b
        total[alive] += part
        go = y >= m  # まだ残りがあるもの
        alive, y, m, a = alive[go], y[go], m[go], a[go]
        n, b, m, a = y // m, y % m, a, m
    return total


data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M, R = data[1:].reshape(-1, 3).T
n = np.where(N >= R, (N - R) // M + 1, 0)
ans = n * R + n * (n - 1) // 2 * M  # k = 0 のとき
for k in range(1, 30):
    ans -= floor_sum(n, np.full(len(n), 1 << k), M, R)
print("\n".join(map(str, ans.tolist())))
