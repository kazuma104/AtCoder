import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    X = np.array(data[1:1 + 2 * N:2], dtype=np.int64)
    Y = np.array(data[2:2 + 2 * N:2], dtype=np.int64)
    Q, G0, Ra, Rb = data[1 + 2 * N:]
    MOD = 2**31 - 1

    def generate(first):  # first から始めて、3 つおきの乱数を Q 個作る
        G = np.empty(Q, dtype=np.int64)
        G[0] = G0 * pow(48271, first, MOD) % MOD
        n = 1
        while n < Q:
            m = min(n, Q - n)
            G[n:n + m] = G[:m] * pow(48271, 3 * n, MOD) % MOD
            n += m
        return G

    A = generate(1) % (2 * Ra + 1) - Ra
    B = (generate(2) * MOD + generate(3)) % (2 * Rb + 1) - Rb
    order = np.argsort(A)
    A, B = A[order], B[order]
    size = max(1, int(Q**0.5))
    ans = 0
    for s in range(0, Q, size):
        a, b = A[s:s + size], B[s:s + size]
        p, q = Y - a[0] * X, Y - a[-1] * X
        order = np.argsort(b)
        a, b = a[order], b[order]
        l = np.searchsorted(b, np.minimum(p, q), side="right")
        r = np.searchsorted(b, np.maximum(p, q), side="right")
        ans += int(l.sum())
        # 点ごとに、l 番目から r - 1 番目の直線を直接調べる
        width = r - l
        point = np.repeat(np.arange(N), width)
        start = np.cumsum(width) - width
        line = np.arange(len(point)) - start[point] + l[point]
        ans += int(np.count_nonzero(b[line] <= Y[point] - a[line] * X[point]))
    print(ans)


main()
