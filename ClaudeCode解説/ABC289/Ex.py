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


A, B, C, T = map(int, input().split())
low = min(A, B, C)
places = [(x - low) // 2 for x in (A, B, C)]
size = T + max(places) + 1
fact = [1] * size
for i in range(1, size):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * size
inv[-1] = pow(fact[-1], MOD - 2, MOD)
for i in range(size - 1, 0, -1):
    inv[i - 1] = inv[i] * i % MOD
fact = np.array(fact, dtype=np.int64)
inv = np.array(inv, dtype=np.int64)
cube = fact[:T + 1] * fact[:T + 1] % MOD * fact[:T + 1] % MOD


def meet(places):
    F = np.ones(T + 1, dtype=np.int64)
    G = np.ones(T + 1, dtype=np.int64)
    for a in places:
        part = np.zeros(T + 1, dtype=np.int64)
        if a <= T:
            part[a:] = inv[:T + 1 - a]
        F = F * part % MOD
        G = G * inv[a:a + T + 1] % MOD
    return convolve(F, G)[:T + 1] * cube % MOD


P = meet(places)
Q = meet([0, 0, 0])
# 1 ÷ Q（Q[0] = 1）
g = np.array([1], dtype=np.int64)
while len(g) <= T:
    m = min(2 * len(g), T + 1)
    h = -convolve(Q[:m], g)[:m] % MOD
    h[0] = (h[0] + 2) % MOD
    g = convolve(g, h)[:m]
total = int((P * g[::-1] % MOD).sum() % MOD)  # x^T の係数だけ求める
print(total * pow(pow(8, T, MOD), MOD - 2, MOD) % MOD)
