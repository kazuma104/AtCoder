import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    X = data[2:2 + 2 * N:2] * 2
    Y = data[3:3 + 2 * N:2] * 2
    C, SX, SY = [0], [0], [0]
    for i in range(2 * N - 1):
        c = X[i] * Y[i + 1] - X[i + 1] * Y[i]
        C.append(C[-1] + c)
        SX.append(SX[-1] + c * (X[i] + X[i + 1]))
        SY.append(SY[-1] + c * (Y[i] + Y[i + 1]))
    out = []
    p = 2 + 2 * N
    for i in range(p, p + 2 * Q, 2):
        u, v = data[i] - 1, data[i + 1] - 1
        if v < u:
            v += N
        c = X[v] * Y[u] - X[u] * Y[v]  # 最後の辺
        area = 3 * (C[v] - C[u] + c)
        x = SX[v] - SX[u] + c * (X[u] + X[v])
        y = SY[v] - SY[u] + c * (Y[u] + Y[v])
        out.append(f"{x / area} {y / area}")
    print("\n".join(out))


main()
