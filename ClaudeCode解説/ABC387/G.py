import numpy as np

MOD = 998244353


def convolve(f, g, limit):  # 15 ビットずつに分けて FFT で掛ける
    n = min(len(f) + len(g) - 1, limit)
    size = 1 << (len(f) + len(g)).bit_length()
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


def inverse(f):  # 1 / f
    g = np.array([pow(int(f[0]), -1, MOD)], dtype=np.int64)
    while len(g) < len(f):
        n = min(2 * len(g), len(f))
        h = -convolve(f[:n], g, n) % MOD
        h[0] += 2
        g = convolve(g, h, n)
    return g


N = int(input())
fact = 1
inv = [0, 1]
for i in range(2, N + 1):
    fact = fact * i % MOD
    inv.append(-(MOD // i) * inv[MOD % i] % MOD)
inv = np.array(inv, dtype=np.int64)  # inv[i] = 1 / i
prime = np.ones(N + 1, dtype=bool)
prime[:2] = False
for p in range(2, int(N**0.5) + 1):
    if prime[p]:
        prime[p * p::p] = False
prime[2:3] = False
G = np.zeros(N + 1, dtype=np.int64)
G[prime] = N * pow(2, -1, MOD) % MOD
G[1] = N

F = np.array([1], dtype=np.int64)
while len(F) < N + 1:
    n = min(2 * len(F), N + 1)
    f = np.zeros(n, dtype=np.int64)
    f[:len(F)] = F
    slope = f[1:] * np.arange(1, n) % MOD  # F'
    log = np.zeros(n, dtype=np.int64)
    log[1:] = convolve(slope, inverse(f), n - 1) * inv[1:n] % MOD
    h = (G[:n] - log) % MOD
    h[0] += 1
    F = convolve(F, h, n)
print(int(F[N]) * fact % MOD * pow(N * N, -1, MOD) % MOD)
