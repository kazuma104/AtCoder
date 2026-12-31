import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    INF = 1 << 50
    d = np.full((N + 1, N + 1), INF, dtype=np.int64)  # 0 番は「空」
    d[np.arange(N + 1), np.arange(N + 1)] = 0
    p = 2
    for _ in range(M):
        a, b, c = data[p:p + 3]
        p += 3
        if 2 * c < d[a, b]:
            d[a, b] = d[b, a] = 2 * c
    K, T = data[p], data[p + 1]
    for x in data[p + 2:p + 2 + K]:
        d[0, x] = d[x, 0] = T  # 2 倍しているので T
    p += 2 + K
    for k in range(N + 1):
        np.minimum(d, d[:, k, None] + d[k], out=d)

    def add(u, v, w):
        nonlocal d
        if w < d[u, v]:
            new = d[:, u, None] + (d[v] + w)
            d = np.minimum(d, np.minimum(new, new.T))

    Q = data[p]
    p += 1
    for _ in range(Q):
        if data[p] == 1:
            add(data[p + 1], data[p + 2], 2 * data[p + 3])
            p += 4
        elif data[p] == 2:
            add(0, data[p + 1], T)
            p += 2
        else:
            p += 1
            e = d[1:, 1:]
            print(int(e[e < INF].sum()) // 2)


main()
