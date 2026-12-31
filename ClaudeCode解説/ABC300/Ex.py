import numpy as np

MOD = 998244353
K, N = map(int, input().split())
n = 2 * K + 1
size = 1 << (n - 1).bit_length()
size = max(size, 2)

P = (1 - np.arange(K + 1, dtype=np.int64)) % MOD
P[K] = 0
Q = np.full(K + 1, MOD - 1, dtype=np.int64)
Q[0] = 1
while N > 0:
    R = Q.copy()  # Q(-x)
    R[1::2] = -R[1::2] % MOD
    both = np.stack([P, Q])
    # both に R を掛ける（15 ビットずつに分けて FFT）
    f1, f2 = np.fft.rfft(both >> 15, size), np.fft.rfft(both & 32767, size)
    g1, g2 = np.fft.rfft(R >> 15, size), np.fft.rfft(R & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:, :n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:, :n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:, :n]).astype(np.int64) % MOD
    up, down = (((a << 15) + b) % MOD * 32768 + c) % MOD
    P = up[0::2].copy()
    if N & 1:
        P[:K] += up[1::2]
        P %= MOD
    Q = down[0::2]
    N >>= 1
print(int(P[0]) * pow(int(Q[0]), MOD - 2, MOD) % MOD)
