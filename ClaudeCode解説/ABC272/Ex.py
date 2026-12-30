import numpy as np

MOD = 998244353


def convolve(f, g):  # 15 ビットずつに分けて FFT で掛ける（何行でも同時に）
    n = f.shape[-1] + g.shape[-1] - 1
    size = 1 << max(1, (n - 1).bit_length())
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[..., :n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[..., :n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[..., :n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


N = int(input())
A = sorted(map(int, input().split()))

# 1. P(x) = Π (x + b_i - i)
size = 1
while size < N:
    size *= 2
P = np.zeros((size, 2), dtype=np.int64)
P[:, 0] = 1  # 足りない所は 1 を掛ける
P[:N, 0] = [(a + 1 - i) % MOD for i, a in enumerate(A)]
P[:N, 1] = 1
while len(P) > 1:
    P = convolve(P[::2], P[1::2])
P = P[0][:N + 1]

fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (N + 1)
inv[N] = pow(fact[N], MOD - 2, MOD)
for i in range(N, 0, -1):
    inv[i - 1] = inv[i] * i % MOD

# 2. 1 ÷ (1 + e^t)
f = np.array(inv, dtype=np.int64)
f[0] = 2
half = (MOD + 1) // 2
g = np.array([half], dtype=np.int64)
while len(g) <= N:
    m = min(2 * len(g), N + 1)
    h = -convolve(f[:m], g)[:m] % MOD
    h[0] = (h[0] + 2) % MOD
    g = convolve(g, h)[:m]

# 3. 置きかえて足す
moment = np.array(fact, dtype=np.int64) * g % MOD
total = int((P * moment % MOD).sum() % MOD)
E = total * 2 * pow(-2, N, MOD) % MOD * inv[N] % MOD
print(N * (1 + E) % MOD * half % MOD)
