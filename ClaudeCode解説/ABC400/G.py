import sys


LOW = -(1 << 60)


def larger(a, b):  # max(a, b) を、if を使わずに計算する
    d = a - b
    return a - (d & d >> 63)


def h(X, Y, Z, K, mu):
    # a = 全部偶数、b, c, d = X だけ・Y だけ・Z だけ奇数、
    # e, f, g = XY・XZ・YZ が奇数、k = 全部奇数
    a = 0
    b = c = d = e = f = g = k = LOW
    for i in range(len(X)):
        x, y, z = X[i] - mu, Y[i] - mu, Z[i] - mu
        a, b, c, d, e, f, g, k = (
            larger(larger(a, b + x), larger(c + y, d + z)),
            larger(larger(b, a + x), larger(e + y, f + z)),
            larger(larger(c, e + x), larger(a + y, g + z)),
            larger(larger(d, f + x), larger(g + y, a + z)),
            larger(larger(e, c + x), larger(b + y, k + z)),
            larger(larger(f, d + x), larger(k + y, b + z)),
            larger(larger(g, k + x), larger(d + y, c + z)),
            larger(larger(k, g + x), larger(f + y, e + z)),
        )
    return a + 2 * K * mu


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    out = []
    for _ in range(data[0]):
        N, K = data[p], data[p + 1]
        p += 2
        X = [2 * x for x in data[p:p + 3 * N:3]]
        Y = [2 * x for x in data[p + 1:p + 3 * N:3]]
        Z = [2 * x for x in data[p + 2:p + 3 * N:3]]
        p += 3 * N

        low, high = 0, 2 * 10**9 + 1  # h が増え始める場所を探す
        while low < high:
            m = (low + high) // 2
            if h(X, Y, Z, K, m) <= h(X, Y, Z, K, m + 1):
                high = m
            else:
                low = m + 1
        out.append(h(X, Y, Z, K, low) // 2)
    print("\n".join(map(str, out)))


main()
