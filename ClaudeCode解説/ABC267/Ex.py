import numpy as np

MOD = 998244353
N, M = map(int, input().split())
A = list(map(int, input().split()))

fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (N + 1)
inv[N] = pow(fact[N], MOD - 2, MOD)
for i in range(N, 0, -1):
    inv[i - 1] = inv[i] * i % MOD
fact = np.array(fact, dtype=np.int64)
inv = np.array(inv, dtype=np.int64)


def convolve(f, g):  # 15 ビットずつに分けて FFT で掛ける
    n = len(f) + len(g) - 1
    size = 1 << max(1, (n - 1).bit_length())
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


def coefficient(sign):  # Π (1 + sign × x^(A_i)) の x^M の係数
    polys = [np.ones(1, dtype=np.int64)] * 2
    for v in range(1, 11):
        c = A.count(v)
        if c:
            k = np.arange(c + 1)
            binomial = fact[c] * inv[:c + 1] % MOD * inv[c::-1] % MOD
            if sign < 0:
                binomial[1::2] = -binomial[1::2] % MOD
            f = np.zeros(v * c + 1, dtype=np.int64)
            f[v * k] = binomial
            polys.append(f)
    while len(polys) > 2:  # 短いものから掛ける
        polys.sort(key=len)
        polys = polys[2:] + [convolve(polys[0], polys[1])]
    f, g = polys
    low, high = max(0, M - len(g) + 1), min(M, len(f) - 1)
    if low > high:
        return 0
    i = np.arange(low, high + 1)
    return int((f[i] * g[M - i] % MOD).sum() % MOD)


print((coefficient(1) - coefficient(-1)) * pow(2, MOD - 2, MOD) % MOD)
