import sys
import numpy as np

MOD = 998244353
fft, ifft = np.fft.fft, np.fft.ifft
rfft, irfft = np.fft.rfft, np.fft.irfft


def join(high, mid, low):  # 15 ビットずつに分けた結果を合わせる
    high = np.rint(high).astype(np.int64) % MOD
    mid = np.rint(mid).astype(np.int64) % MOD
    low = np.rint(low).astype(np.int64)
    return (((high << 15) + mid) % MOD * (1 << 15) + low) % MOD


def convolve(f, g):
    n = len(f) + len(g) - 1
    size = 1 << (n - 1).bit_length()
    f1, f2 = rfft(f >> 15, size), rfft(f & 32767, size)
    g1, g2 = rfft(g >> 15, size), rfft(g & 32767, size)
    return join(irfft(f1 * g1, size), irfft(f1 * g2 + f2 * g1, size), irfft(f2 * g2, size))[:n]


def inverse(f, n):  # f × g = 1 となる g を n 項まで
    g = np.array([pow(int(f[0]), -1, MOD)], dtype=np.int64)
    k = 1
    while k < n:
        k *= 2
        h = -convolve(convolve(g, g), f[:k])[:k]
        h[:k // 2] += 2 * g
        g = h % MOD
    return g[:n]


def survive(N, A, M):  # f[0], f[1], ... を求める
    n = 1 << (N - 1).bit_length()
    # 分子は P、分母は 1 + y Q。x^(n-1) の係数が答えになるように、分子をずらす
    P = np.zeros((n, 1), dtype=np.int64)
    P[n - N:] = 1
    Q = np.zeros((n, 1), dtype=np.int64)
    Q[A[A < n]] = MOD - pow(M, -1, MOD)
    m = 1
    while n > 1:
        def spectrum(X):
            return fft(rfft(X, 2 * m, axis=1), 2 * n, axis=0)

        def back(X):
            return irfft(ifft(X, axis=0)[:n // 2], 2 * m, axis=1)

        p1, p2 = spectrum(P >> 15), spectrum(P & 32767)
        q1, q2 = spectrum(Q >> 15), spectrum(Q & 32767)
        half = np.exp(np.arange(n) * (1j * np.pi / n))[:, None] / 2

        def odd(X, Y):  # X(x) Y(-x) の奇数次の部分
            return (X[:n] * Y[n:] - X[n:] * Y[:n]) * half

        U = join(back(odd(p1, q1)), back(odd(p1, q2) + odd(p2, q1)), back(odd(p2, q2)))
        V = join(
            back(q1[:n] * q1[n:]),
            back(q1[:n] * q2[n:] + q2[:n] * q1[n:]),
            back(q2[:n] * q2[n:]),
        )
        new_P = np.zeros((n // 2, 2 * m), dtype=np.int64)
        new_P[:, 1:] = U[:, :-1]
        new_P[:, :m] += P[1::2]
        new_Q = np.zeros((n // 2, 2 * m), dtype=np.int64)
        new_Q[:, 1:] = V[:, :-1]
        new_Q[:, :m] += 2 * Q[::2]
        P, Q = new_P % MOD, new_Q % MOD
        n //= 2
        m *= 2
    return P[0]


def main():
    N, M, L = map(int, sys.stdin.readline().split())
    A = np.array(sys.stdin.readline().split(), dtype=np.int64)
    turns = (N - 1) // int(A[0]) + 1  # これだけ振れば、必ず着く
    f = np.zeros(turns + 1, dtype=np.int64)
    f[:turns] = survive(N, A, M)[:turns]
    a, b = f[1:], f[:turns]
    w = (b - a) % MOD * np.array([pow(x, L, MOD) for x in b.tolist()], dtype=np.int64) % MOD
    # 分数 w / (b - a y) を、2 つずつ通分して足す
    size = 1 << (turns - 1).bit_length()
    num = np.zeros((size, 1), dtype=np.int64)
    den = np.zeros((size, 2), dtype=np.int64)
    num[:turns, 0] = w
    den[:, 0] = 1
    den[:turns, 0] = b
    den[:turns, 1] = -a % MOD
    while size > 1:
        size //= 2
        p, q, r, s = num[::2], den[::2], num[1::2], den[1::2]
        k = num.shape[1]
        if k <= 16:  # 小さいうちは、そのまま掛ける
            num = np.zeros((size, 2 * k), dtype=np.int64)
            den = np.zeros((size, 2 * k + 1), dtype=np.int64)
            for i in range(k + 1):
                num[:, i:i + k] += p * s[:, i:i + 1] % MOD + r * q[:, i:i + 1] % MOD
                den[:, i:i + k + 1] += q * s[:, i:i + 1] % MOD
            num %= MOD
            den %= MOD
        else:
            z = 4 * k
            p1, p2, q1, q2, r1, r2, s1, s2 = [
                rfft(x, z) for t in (p, q, r, s) for x in (t >> 15, t & 32767)
            ]
            num = join(
                irfft(p1 * s1 + r1 * q1, z),
                irfft(p1 * s2 + p2 * s1 + r1 * q2 + r2 * q1, z),
                irfft(p2 * s2 + r2 * q2, z),
            )[:, :2 * k]
            den = join(irfft(q1 * s1, z), irfft(q1 * s2 + q2 * s1, z), irfft(q2 * s2, z))[:, :2 * k + 1]
    bottom = np.zeros(L, dtype=np.int64)
    bottom[:min(L, den.shape[1])] = den[0][:L]
    ans = convolve(num[0][:L], inverse(bottom, L))[:L]
    print("\n".join(map(str, ans.tolist())))


main()
