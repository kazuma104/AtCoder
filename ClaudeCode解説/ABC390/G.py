import numpy as np

MOD = 998244353


def convolve(f, g):  # 15 ビットずつに分けて FFT で掛ける
    n = len(f) + len(g) - 1
    size = 1 << n.bit_length()
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


N = int(input())
fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (N + 1)
inv[N] = pow(fact[N], -1, MOD)
for i in range(N, 0, -1):
    inv[i - 1] = inv[i] * i % MOD

whole = np.array([1], dtype=np.int64)
groups = []  # (10^k, k 桁の数の合計)
k = 1
while 10 ** (k - 1) <= N:
    low, high = 10 ** (k - 1), min(N, 10**k - 1)
    c = high - low + 1
    base = 10**k % MOD
    poly = []
    p = 1
    for t in range(c + 1):
        poly.append(fact[c] * inv[t] % MOD * inv[c - t] % MOD * p % MOD)
        p = p * base % MOD
    whole = convolve(whole, np.array(poly, dtype=np.int64))
    groups.append((base, (low + high) * c // 2))
    k += 1
whole = whole.tolist()
ways = [fact[t] * fact[N - 1 - t] % MOD for t in range(N)]
ans = 0
for base, total in groups:
    q = 0
    s = 0
    for t in range(N):
        q = (whole[t] - base * q) % MOD
        s += q * ways[t]
    ans += s % MOD * total
print(ans % MOD)
