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


N, B = map(int, input().split())
total = pow(2, B, MOD)
q_fact = [1] * (N + 1)  # Π (2^i - 1)
independent = [1] * (N + 1)  # Π (2^B - 2^i)
power = 1
for i in range(1, N + 1):
    power = power * 2 % MOD
    q_fact[i] = q_fact[i - 1] * (power - 1) % MOD
    independent[i] = independent[i - 1] * (total - power) % MOD
inverse = [1] * (N + 1)
inverse[N] = pow(q_fact[N], MOD - 2, MOD)
for i in range(N, 0, -1):
    inverse[i - 1] = inverse[i] * (pow(2, i, MOD) - 1) % MOD

inv = np.array(inverse, dtype=np.int64)
F = convolve(np.array(independent, dtype=np.int64) * inv % MOD, inv)[:N + 1]
F = F * np.array(q_fact, dtype=np.int64) % MOD

# x(x-1)...(x-(N-2)) の係数
size = 1
while size < N:
    size *= 2
P = np.zeros((size, 2), dtype=np.int64)
P[:, 0] = 1
P[:N - 1, 0] = -np.arange(N - 1) % MOD
P[:N - 1, 1] = 1
while len(P) > 1:
    P = convolve(P[::2], P[1::2])
before = P[0][:N]  # N - 1 個のとき
after = np.zeros(N + 1, dtype=np.int64)  # さらに (x - (N-1)) を掛ける
after[1:] = before
after[:N] = (after[:N] - before * (N - 1)) % MOD

f1 = int((before * F[:N] % MOD).sum() % MOD)
f2 = int((after * F % MOD).sum() % MOD)
print((f1 * (total - (N - 1)) - f2) % MOD)
