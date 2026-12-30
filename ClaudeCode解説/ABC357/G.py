import sys
import numpy as np

MOD = 998244353


def fft(f, size):  # 15 ビットずつに分けて FFT
    return np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)


def back(H, L, size, n, M):  # H, M, L から掛け算の結果にもどす
    a = np.rint(np.fft.irfft(H, size)[:n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(M, size)[:n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(L, size)[:n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


def product(F, G):
    return F[0] * G[0], F[0] * G[1] + F[1] * G[0], F[1] * G[1]


def multiply(f, g, n):
    size = 1 << (len(f) + len(g) - 1).bit_length()
    H, M, L = product(fft(f, size), fft(g, size))
    return back(H, L, size, n, M)


def inverse(f, n):  # f[0] = 1 の逆数
    g = np.ones(1, dtype=np.int64)
    while len(g) < n:
        m = min(2 * len(g), n)
        h = multiply(f[:m], g, m)
        h = -h % MOD
        h[0] = (h[0] + 2) % MOD
        g = multiply(g, h, m)
    return g


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    walls = sorted(zip(data[2::2], data[3::2]))
    n = N // 2
    top = 2 * N + 5
    fact = [1] * (top + 1)
    for i in range(1, top + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (top + 1)
    inv[top] = pow(fact[top], MOD - 2, MOD)
    for i in range(top, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    fact = np.array(fact, dtype=np.int64)
    inv = np.array(inv, dtype=np.int64)

    def ways(down, right):  # 下に down、右に right 進む道の数（マイナスなら 0）
        ok = (down >= 0) & (right >= 0)
        d, r = np.where(ok, down, 0), np.where(ok, right, 0)
        return np.where(ok, fact[d + r] * inv[d] % MOD * inv[r] % MOD, 0)

    d = np.arange(n)
    p, q, u = ways(2 * d, 2 * d), ways(2 * d + 1, 2 * d), ways(2 * d - 1, 2 * d)
    det = (multiply(p, p, n) - multiply(q, u, n)) % MOD
    det = inverse(det, n)
    size = 1 << (2 * n - 1).bit_length()
    P, Qq, U = (fft(multiply(f, det, n), size) for f in (p, q, u))

    t = np.arange(1, n + 1)
    X = np.zeros(n, dtype=np.int64)  # a_t で初めて外に出る道の数
    Y = np.zeros(n, dtype=np.int64)  # b_t
    sources = []
    result = 0
    for i, j in [(1, 1)] + walls + [(N, N)]:
        if sources:
            # (i, j) に着く、正しい道の数
            w = sum(c * int(ways(np.array(i - a), np.array(j - b))) for a, b, c in sources)
            w -= int((X * ways(i - 2 * t, j - 2 * t - 1) % MOD).sum())
            w -= int((Y * ways(i - 2 * t + 1, j - 2 * t - 1) % MOD).sum())
            w %= MOD
        else:
            w = MOD - 1  # 始点は +1 本
        if (i, j) == (N, N):
            result = w
            break
        c = -w % MOD
        if c == 0:
            continue
        sources.append((i, j, c))
        Ra = ways(2 * t - i, 2 * t + 1 - j)
        Rb = ways(2 * t - 1 - i, 2 * t + 1 - j)
        Ra, Rb = fft(Ra, size), fft(Rb, size)
        H1, M1, L1 = product(Ra, P)
        H2, M2, L2 = product(Rb, Qq)
        X = (X + c * back(H1 - H2, L1 - L2, size, n, M1 - M2)) % MOD
        H1, M1, L1 = product(Rb, P)
        H2, M2, L2 = product(Ra, U)
        Y = (Y + c * back(H1 - H2, L1 - L2, size, n, M1 - M2)) % MOD
    print(result)


main()
