import numpy as np

MOD = 998244353


def convolve(f, g):  # 15 ビットずつに分けて FFT で掛ける
    n = len(f) + len(g) - 1
    size = 1 << (n - 1).bit_length()
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    a = np.rint(np.fft.irfft(f1 * g1, size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(f1 * g2 + f2 * g1, size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(f2 * g2, size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


def main():
    N = int(input())
    A = [0] + list(map(int, input().split()))
    n = N + 1
    F = np.zeros(n, dtype=np.int64)
    G = np.zeros(n, dtype=np.int64)
    total = 0  # G_0 + ... + G_{n-1}

    def solve(l, r):
        nonlocal total
        if r - l <= 128:
            for i in range(l, r):
                x = A[i] * total % MOD if i > 0 else 1
                F[i] = x
                # F_i と、F_0 〜 F_{r-i-1} の積
                size = min(i, r - i) if l == 0 else r - i
                G[i:i + size] += 2 * x * F[:size] % MOD
                if l == 0 and 2 * i < r:
                    G[2 * i] += x * x % MOD
                total = (total + int(G[i])) % MOD
            return
        m = (l + r + 1) // 2  # 左を長めにして、いつも r - l <= l にする
        solve(l, m)
        if l == 0:
            h = convolve(F[:m], F[:m])[m:r]
            G[m:m + len(h)] += h
        else:
            h = convolve(F[l:m], F[:r - l])[m - l:r - l]
            G[m:r] += 2 * h
        G[m:r] %= MOD
        solve(m, r)

    solve(0, n)
    print(*F[1:].tolist())


main()
