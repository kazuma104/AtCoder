import numpy as np

MOD = 998244353


def convolve(f, g):  # 15 ビットずつに分けて FFT で掛ける
    n = len(f) + len(g) - 1
    size = 1 << (n - 1).bit_length() if n > 1 else 2
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


N, K = map(int, input().split())
fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (N + 1)
inv[N] = pow(fact[N], -1, MOD)
for i in range(N, 0, -1):
    inv[i - 1] = inv[i] * i % MOD
F, I = np.array(fact, dtype=np.int64), np.array(inv, dtype=np.int64)

f = np.array([1], dtype=np.int64)  # f_0 = 1
n = 0
for bit in bin(N - 1)[2:]:
    if n > 0:
        # f(x + n) を求める
        power = [1] * (n + 1)
        for i in range(1, n + 1):
            power[i] = power[i - 1] * n % MOD
        a = f * F[:n + 1] % MOD
        b = np.array(power, dtype=np.int64) * I[:n + 1] % MOD
        g = convolve(a, b[::-1])[n:] * I[:n + 1] % MOD
        f = convolve(f, g)
        n *= 2
    if bit == "1":  # (x + n) を 1 つ掛ける
        new = np.zeros(n + 2, dtype=np.int64)
        new[1:] = f
        new[:-1] += f * n % MOD
        f = new % MOD
        n += 1
m = np.arange(N)
m = m[(m >= abs(K)) & ((m + K) % 2 == 0)]
a = (m + K) // 2
print(int((f[m] * F[m] % MOD * I[a] % MOD * I[m - a] % MOD).sum()) % MOD)
