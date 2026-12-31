import numpy as np

MOD = 998244353
N, M, K, L = map(int, input().split())
A = np.array(input().split(), dtype=np.int64)
B = np.array(input().split(), dtype=np.int64)
n = 2 * (M + 1)


def fast_size(n):  # n 以上で、2, 3, 5 だけの積になる数（FFT が速い）
    while True:
        m = n
        for p in (2, 3, 5):
            while m % p == 0:
                m //= p
        if m == 1:
            return n
        n += 1


size = fast_size(2 * n)


def multiply(f, g):  # 長さ n の輪の上の掛け算
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:2 * n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:2 * n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:2 * n]).astype(np.int64) % MOD
    h = (((a << 15) + b) % MOD * 32768 + c) % MOD
    return (h[:n] + h[n:]) % MOD  # はみ出した分を 1 周もどす


power = np.zeros(n, dtype=np.int64)
power[0] = 1
for bit in bin(N - 1)[2:]:
    power = multiply(power, power)
    if bit == "1":
        power = (power + np.roll(power, 1) + np.roll(power, -1)) % MOD
start = np.bincount(A, minlength=n) - np.bincount(n - A, minlength=n)
last = multiply(start % MOD, power)
print(int(last[B].sum() % MOD))
