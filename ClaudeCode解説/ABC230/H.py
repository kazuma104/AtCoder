import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.read().split()))
    W, K = data[0], data[1]
    MOD = 998244353
    gold = [0] * (W + 1)
    for w in data[2:]:
        gold[w] = 1

    BLOCK = 32
    SIZE = BLOCK
    while SIZE < W:
        SIZE *= 2
    c = [0] * (SIZE + 1)
    h = [0] * (SIZE + 1)
    total = [0] * (SIZE + 1)  # Σ c[i] h[n-i] の途中の値
    inverse = [0, 1] + [0] * SIZE
    for i in range(2, SIZE + 1):
        inverse[i] = (MOD - MOD // i) * inverse[MOD % i] % MOD
    HIGH = pow(2, 30, MOD)
    saved = {}  # 先頭の部分の FFT

    def split_fft(a, size):
        a = np.array(a, dtype=np.int64)
        return np.fft.rfft(a >> 15, size), np.fft.rfft(a & 32767, size)

    def back(x, size):
        return np.rint(np.fft.irfft(x, size)).astype(np.int64) % MOD

    def solve(l, r):
        if l >= W:
            return
        if r - l == BLOCK:
            for n in range(l, min(r, W)):
                if n == 0:
                    h[0] = 1
                    continue
                # c[n] を決める。a[n] = h[n-1]（n >= 2）
                b = gold[n] + (h[n - 1] if n >= 2 else 0)
                x = n * b % MOD
                for j in range(n, W, n):
                    c[j] += x
                c[n] %= MOD
                # この範囲の中同士の影響
                s = total[n]
                if l == 0:
                    for i in range(1, n + 1):
                        s += c[i] * h[n - i]
                else:
                    for i in range(l, n):
                        s += c[i] * h[n - i] + h[i] * c[n - i]
                    s += c[n]  # c[n] × h[0]
                h[n] = s * inverse[n] % MOD
            return
        m = (l + r) // 2
        solve(l, m)
        if m >= W:
            return
        size = r - l
        if l == 0:
            c1, c0 = split_fft(c[:m], size)
            h1, h0 = split_fft(h[:m], size)
            parts = [(c1, c0, h1, h0)]
        else:
            if size not in saved:
                saved[size] = split_fft(c[:size], size) + split_fft(h[:size], size)
            C1, C0, H1, H0 = saved[size]
            c1, c0 = split_fft(c[l:m], size)
            h1, h0 = split_fft(h[l:m], size)
            parts = [(c1, c0, H1, H0), (h1, h0, C1, C0)]
        high = sum(p * q for p, _, q, _ in parts)
        middle = sum(p * t + s * q for p, s, q, t in parts)
        low = sum(s * t for _, s, _, t in parts)
        result = (back(high, size) * HIGH + back(middle, size) * 32768 + back(low, size)) % MOD
        for i, x in enumerate(result[m - l:].tolist(), m):
            total[i] += x
        solve(m, r)

    solve(0, SIZE)
    print("\n".join(map(str, h[1:W])))


main()
