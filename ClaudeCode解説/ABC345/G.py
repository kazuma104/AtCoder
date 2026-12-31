import numpy as np

MOD = 998244353


def fast_size(n):  # n 以上で、2, 3, 5 だけでできた数
    best = 1 << n.bit_length()
    five = 1
    while five < best:
        x = five
        while x < best:
            y = x
            while y < n:
                y *= 2
            best = min(best, y)
            x *= 3
        five *= 5
    return best


def split(f, size):  # 15 ビットずつに分けて FFT
    return np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)


def multiply(F, G, size, n):
    a = np.rint(np.fft.irfft(F[0] * G[0], size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(F[0] * G[1] + F[1] * G[0], size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(F[1] * G[1], size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


def main():
    N, K = map(int, input().split())
    m = N - 1
    k = 1
    P = np.ones((m + 1, 1), dtype=np.int64)  # [x の次数][y の次数]
    Q = np.zeros((m + 1, 2), dtype=np.int64)  # 1 - y f(x)
    Q[0, 0] = 1
    Q[1:K + 1, 1] = MOD - 1
    while m > 0:
        width = 2 * k + 1  # 掛けた後の y の次数は 2k 以下
        P1 = np.zeros((m + 1, width), dtype=np.int64)
        Q1 = np.zeros((m + 1, width), dtype=np.int64)
        P1[:, :k] = P
        Q1[:, :k + 1] = Q
        R = Q1.copy()  # Q(-x)
        R[1::2] = (MOD - R[1::2]) % MOD
        size = fast_size((2 * m + 1) * width)
        n = (m + 1) * width
        FP, FQ, FR = split(P1.ravel(), size), split(Q1.ravel(), size), split(R.ravel(), size)
        P = multiply(FP, FR, size, n).reshape(m + 1, width)[m % 2::2, :2 * k]
        Q = multiply(FQ, FR, size, n).reshape(m + 1, width)[::2]
        m //= 2
        k *= 2
    ways = P[0].tolist() + [0]
    inv = pow(K, MOD - 2, MOD)
    power = 1
    before = 1  # q_0
    out = []
    for i in range(1, N + 1):
        power = power * inv % MOD
        now = ways[i] * power % MOD if i < N else 0
        out.append((before - now) % MOD)
        before = now
    print("\n".join(map(str, out)))


main()
