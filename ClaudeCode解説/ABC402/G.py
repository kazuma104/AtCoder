import sys
import numpy as np


def floor_sums(n, a, b, c):  # k = 0 〜 n についての F, G, H
    size = len(n)
    F, G, H = (np.zeros(size, dtype=np.int64) for _ in range(3))
    if size == 0:
        return F, G, H
    p, a = np.divmod(a, c)
    q, b = np.divmod(b, c)
    m = (a * n + b) // c
    go = np.flatnonzero(m > 0)  # m = 0 なら、全部 0
    if len(go):
        N, A, B, C, m = n[go], a[go], b[go], c[go], m[go]
        f, g, h = floor_sums(m - 1, C, C - B - 1, A)
        F[go] = x = N * m - f
        G[go] = (m * N * (N + 1) - h - f) // 2
        H[go] = N * m * (m + 1) - 2 * g - 2 * f - x
    s0 = n + 1
    s1 = n * (n + 1) // 2
    s2 = n * (n + 1) * (2 * n + 1) // 6
    H += p * p * s2 + q * q * s0 + 2 * p * q * s1 + 2 * q * F + 2 * p * G
    G += p * s2 + q * s1
    F += p * s1 + q * s0
    return F, G, H


data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M, A, B1, B2 = data[1:].reshape(-1, 5).T
B1, B2 = np.minimum(B1, B2), np.maximum(B1, B2)


def squares(B):  # Σ ((Ak + B) mod M)² と、F
    n = N - 1
    F, G, H = floor_sums(n, A, B, M)
    s1 = n * N // 2
    s2 = n * N * (2 * n + 1) // 6
    total = A * A * s2 + 2 * A * B * s1 + B * B * N
    total += M * M * H - 2 * M * (A * G + B * F)
    return total, F


x, F1 = squares(B1)
y, F2 = squares(B2)
w = F2 - F1
d = B2 - B1
ans = (x + y - w * (M - d) ** 2 - (N - w) * d * d) // 2
print("\n".join(map(str, ans.tolist())))
