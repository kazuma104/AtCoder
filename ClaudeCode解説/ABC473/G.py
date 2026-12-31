import numpy as np

MOD = 998244353


def times(a, b):  # 多項式の積（15 ビットずつに分けて FFT）
    n = len(a) + len(b) - 1
    z = 1 << (n - 1).bit_length() if n > 1 else 2
    a1, a2 = np.fft.rfft(a >> 15, z), np.fft.rfft(a & 32767, z)
    b1, b2 = np.fft.rfft(b >> 15, z), np.fft.rfft(b & 32767, z)
    high = np.rint(np.fft.irfft(a1 * b1, z)[:n]).astype(np.int64) % MOD
    mid = np.rint(np.fft.irfft(a1 * b2 + a2 * b1, z)[:n]).astype(np.int64) % MOD
    low = np.rint(np.fft.irfft(a2 * b2, z)[:n]).astype(np.int64)
    return ((((high << 15) + mid) % MOD << 15) + low) % MOD


def main():
    N, K = map(int, input().split())
    r = 2 * N - K
    if r < 1:
        print(0)
        return
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (N + 1)
    inv[N] = pow(fact[N], -1, MOD)
    for i in range(N, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    answer = inv[N]
    F = np.array(fact, dtype=np.int64)
    G = np.array(inv, dtype=np.int64)

    def shift(f, m):  # f(x + m)
        n = len(f)
        power = [1] * n
        for i in range(1, n):
            power[i] = power[i - 1] * m % MOD
        a = f * F[:n] % MOD
        b = np.array(power, dtype=np.int64) * G[:n] % MOD
        return times(a[::-1], b)[:n][::-1] * G[:n] % MOD

    def add_one(f, c):  # f(x) × (x + c)
        g = np.zeros(len(f) + 1, dtype=np.int64)
        g[1:] = f
        g[:-1] += f * c % MOD
        return g % MOD

    if N == 1:
        print(1)
        return
    f = np.array([0, 1], dtype=np.int64)
    m = 1
    for k in range(N.bit_length() - 2, -1, -1):
        g = shift(f, m)
        odd = N >> k & 1
        if odd:
            g = add_one(g, 2 * m)
        if k == 0:  # 最後は、x^r の係数だけ
            low = max(0, r - len(g) + 1)
            high = min(r, len(f) - 1)
            c = (f[low:high + 1] * g[r - high:r - low + 1][::-1] % MOD).sum()
            print(int(c) % MOD * answer % MOD)
            return
        f = times(f, g)
        m = 2 * m + odd


main()
