import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    X = data[1::2] * 2
    Y = data[2::2] * 2

    def triangle(a, b, c):  # 三角形の面積の 2 倍
        return abs((X[b] - X[a]) * (Y[c] - Y[a]) - (Y[b] - Y[a]) * (X[c] - X[a]))

    S = sum(triangle(0, i, i + 1) for i in range(1, N - 1))
    best = 10**30
    j = 1
    T = 0  # 頂点 i 〜 j の多角形の面積の 2 倍
    for i in range(N):
        if j < i + 1:
            j = i + 1
            T = 0
        while 4 * T < S and j < i + N - 1:
            T += triangle(i, j, j + 1)
            j += 1
            if j - i <= N - 2:
                best = min(best, abs(S - 4 * T))
        if 2 <= j - i <= N - 2:
            best = min(best, abs(S - 4 * T))
        # 1 つ手前の j
        if 2 <= j - 1 - i:
            best = min(best, abs(S - 4 * (T - triangle(i, j - 1, j))))
        T -= triangle(i, i + 1, j)
    print(best)


main()
