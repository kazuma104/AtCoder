from heapq import heapify, heappush, heappop
import numpy as np

MOD = 998244353


def convolve(f, g):  # 15 ビットずつに分けて FFT で掛ける
    n = len(f) + len(g) - 1
    size = 1 << (n - 1).bit_length()
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


N, M = map(int, input().split())
C = list(map(int, input().split()))
inv = [0, 1] + [0] * N
for i in range(2, N + 1):
    inv[i] = MOD - MOD // i * inv[MOD % i] % MOD
count = {}
for c in C:
    count[c] = count.get(c, 0) + 1
polys = []
for number, (c, k) in enumerate(count.items()):
    f = np.zeros(c * k + 1, dtype=np.int64)
    x = 1
    for i in range(k + 1):  # (1 - x^c)^k
        f[c * i] = x
        x = -x * (k - i) % MOD * inv[i + 1] % MOD if i < k else 0
    polys.append((len(f), number, f))
heapify(polys)
number = len(polys)
while len(polys) > 1:
    _, _, f = heappop(polys)
    _, _, g = heappop(polys)
    h = convolve(f, g)
    heappush(polys, (len(h), number, h))
    number += 1
f = polys[0][2].tolist()
print(-sum(f[s] * inv[s] for s in range(1, N + 1)) * N % MOD)
