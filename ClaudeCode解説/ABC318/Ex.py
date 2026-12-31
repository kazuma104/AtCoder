import numpy as np

MOD = 998244353


def convolve(f, g):  # 15 ビットずつに分けて FFT で掛ける
    n = len(f) + len(g) - 1
    size = 1 << max(1, (n - 1).bit_length())
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


N = int(input())
n = N + 1
inv = [0, 1] + [0] * N
for i in range(2, n):
    inv[i] = MOD - MOD // i * inv[MOD % i] % MOD
inv = np.array(inv[:n], dtype=np.int64)


def inverse(f, n):  # 1 / f
    g = np.array([pow(int(f[0]), MOD - 2, MOD)], dtype=np.int64)
    while len(g) < n:
        m = min(2 * len(g), n)
        h = -convolve(f[:m], g)[:m] % MOD
        h[0] = (h[0] + 2) % MOD
        g = convolve(g, h)[:m]
    return g


def log(f, n):  # log f = ∫ f' / f
    d = f[1:] * np.arange(1, len(f)) % MOD
    h = convolve(d, inverse(f, n))[:n - 1]
    return np.concatenate([[0], h * inv[1:n] % MOD])


def exp(f):
    g = np.array([1], dtype=np.int64)
    while len(g) < len(f):
        m = min(2 * len(g), len(f))
        padded = np.concatenate([g, np.zeros(m - len(g), dtype=np.int64)])
        h = (f[:m] - log(padded, m)) % MOD
        h[0] = (h[0] + 1) % MOD
        g = convolve(g, h)[:m]
    return g


fact = 1
for i in range(1, n):
    fact = fact * i % MOD
right = int(exp(inv * inv % MOD)[N])
print((fact * fact * (1 - 2 * right) + fact) % MOD)
