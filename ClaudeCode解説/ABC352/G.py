from heapq import heapify, heappush, heappop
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
    A = list(map(int, input().split()))
    T = sum(A)
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (N + 1)
    inv[N] = pow(fact[N], MOD - 2, MOD)
    for i in range(N, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    count = {}
    for a in A:
        count[a] = count.get(a, 0) + 1
    polys = []
    for number, (a, c) in enumerate(count.items()):
        f = []
        x = fact[c]
        for i in range(c + 1):  # C(c, i) a^i
            f.append(x * inv[i] % MOD * inv[c - i] % MOD)
            x = x * a % MOD
        polys.append((c, number, np.array(f, dtype=np.int64)))
    heapify(polys)
    number = len(polys)
    while len(polys) > 1:
        c, _, f = heappop(polys)
        d, _, g = heappop(polys)
        heappush(polys, (c + d, number, convolve(f, g)))
        number += 1
    e = polys[0][2].tolist()
    # 分母 T (T-1) … (T-k+1) の逆数を、後ろから順に作る
    bottom = 1
    for k in range(N):
        bottom = bottom * (T - k) % MOD
    x = pow(bottom, MOD - 2, MOD)
    ans = 0
    for k in range(N, -1, -1):
        ans += fact[k] * e[k] % MOD * x
        if k > 0:
            x = x * (T - k + 1) % MOD
    print(ans % MOD)


main()
