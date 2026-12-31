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
S = np.zeros(N + 1, dtype=np.int64)
D = np.zeros(N + 1, dtype=np.int64)
for j in range(1, N + 1):  # j 個続けたかたまり
    sign = 1 if j % 2 == 1 else -1
    S[j::j] += sign
    D[j::j] += sign * j
Q = -S % MOD
Q[0] = 1
g = np.array([1], dtype=np.int64)  # 1 ÷ Q
while len(g) <= N:
    m = min(2 * len(g), N + 1)
    h = -convolve(Q[:m], g)[:m] % MOD
    h[0] = (h[0] + 2) % MOD
    g = convolve(g, h)[:m]
g = convolve(g, g)[:N + 1]
print(int((g[::-1] * (D % MOD) % MOD).sum() % MOD))
