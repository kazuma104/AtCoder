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


N, A = map(int, input().split())
f = [0] * (N + 2)
f[1] = A % MOD


def solve(l, r, Q):  # Q は x^l 〜 x^(r-1) の係数。Π (1 + f_i x) を返す
    n = r - l
    if n <= 64:
        Q = Q.copy()
        product = np.zeros(n + 1, dtype=np.int64)
        product[0] = 1
        for t in range(n):
            x = int(Q[t])
            f[l + t] = x
            Q[t + 1:] = (Q[t + 1:] + x * Q[t:-1]) % MOD
            product[1:] = (product[1:] + x * product[:-1]) % MOD
        return product
    m = (l + r) // 2
    left = solve(l, m, Q[:m - l])
    right = solve(m, r, convolve(Q, left)[m - l:n])
    return convolve(left, right)


if N >= 2:
    inv = [0, 1]
    for i in range(2, N + 1):
        inv.append(MOD - MOD // i * inv[MOD % i] % MOD)
    binomial = [1]  # C(A, k)
    for k in range(1, N + 1):
        binomial.append(binomial[-1] * (A - k + 1) % MOD * inv[k] % MOD)
    solve(2, N + 1, np.array(binomial[2:], dtype=np.int64))
print(f[N])
