import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    size = N + Q
    INF = 1 << 60
    X = np.zeros(size, dtype=np.int64)
    Y = np.zeros(size, dtype=np.int64)
    X[:N] = data[2:2 + 2 * N:2]
    Y[:N] = data[3:2 + 2 * N:2]
    D = np.full((size, size), INF, dtype=np.int64)
    D[:N, :N] = abs(X[:N, None] - X[:N]) + abs(Y[:N, None] - Y[:N])
    D[np.arange(N), np.arange(N)] = INF
    near = np.full(size, INF, dtype=np.int64)
    near[:N] = D[:N, :N].min(axis=1)
    label = np.arange(size)  # 点 -> 部分の番号
    n = N
    groups = N
    p = 2 + 2 * N
    out = []
    for _ in range(Q):
        kind = data[p]
        if kind == 1:
            X[n], Y[n] = data[p + 1], data[p + 2]
            p += 3
            d = abs(X[:n] - X[n]) + abs(Y[:n] - Y[n])
            row = np.full(size, INF, dtype=np.int64)
            np.minimum.at(row, label[:n], d)
            D[n] = row
            D[:, n] = row
            near = np.minimum(near, row)
            near[n] = row.min()
            n += 1
            groups += 1
        elif kind == 2:
            p += 1
            if groups == 1:
                out.append(-1)
                continue
            k = int(near.min())
            while groups > 1:
                a = int(near.argmin())
                if near[a] != k:
                    break
                b = int(D[a].argmin())
                row = np.minimum(D[a], D[b])
                row[a] = row[b] = INF
                D[a] = row
                D[:, a] = row
                D[b] = INF
                D[:, b] = INF
                near[a] = row.min()
                near[b] = INF
                label[label == b] = a
                groups -= 1
            out.append(k)
        else:
            u, v = data[p + 1] - 1, data[p + 2] - 1
            p += 3
            out.append("Yes" if label[u] == label[v] else "No")
    print("\n".join(map(str, out)))


main()
