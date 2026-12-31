import sys


def main():
    data = sys.stdin.read().split()
    N = int(data[0])
    S = [[c == "." for c in data[1 + i]] for i in range(3)]
    INF = 1 << 40
    size = 1
    while size < N:
        size *= 2
    # 表の 9 個の数を、9 本の配列で持つ
    X = [[0 if i == j else INF] * (2 * size) for i in range(3) for j in range(3)]
    X0, X1, X2, X3, X4, X5, X6, X7, X8 = X

    def column(c):
        v = c + size
        a, b, d = S[0][c], S[1][c], S[2][c]
        X0[v] = 0 if a else INF
        X4[v] = 0 if b else INF
        X8[v] = 0 if d else INF
        X1[v] = X3[v] = 1 if a and b else INF
        X5[v] = X7[v] = 1 if b and d else INF
        X2[v] = X6[v] = 2 if a and b and d else INF

    def join(v):
        l, r = 2 * v, 2 * v + 1
        a, b, c = X0[r], X1[r], X2[r]
        d, e, f = X3[r], X4[r], X5[r]
        g, h, i = X6[r], X7[r], X8[r]
        x, y, z = X0[l], X1[l], X2[l]
        X0[v] = min(min(x + a, y + d), min(z + g, INF))
        X1[v] = min(min(x + b, y + e), min(z + h, INF))
        X2[v] = min(min(x + c, y + f), min(z + i, INF))
        x, y, z = X3[l], X4[l], X5[l]
        X3[v] = min(min(x + a, y + d), min(z + g, INF))
        X4[v] = min(min(x + b, y + e), min(z + h, INF))
        X5[v] = min(min(x + c, y + f), min(z + i, INF))
        x, y, z = X6[l], X7[l], X8[l]
        X6[v] = min(min(x + a, y + d), min(z + g, INF))
        X7[v] = min(min(x + b, y + e), min(z + h, INF))
        X8[v] = min(min(x + c, y + f), min(z + i, INF))

    for c in range(N):
        column(c)
    for v in range(size - 1, 0, -1):
        join(v)
    out = []
    for i in range(5, 5 + 2 * int(data[4]), 2):
        r, c = int(data[i]) - 1, int(data[i + 1]) - 1
        S[r][c] = not S[r][c]
        column(c)
        v = (c + size) >> 1
        while v:
            join(v)
            v >>= 1
        x = X2[1]
        out.append(x + N - 1 if x < INF else -1)
    print("\n".join(map(str, out)))


main()
