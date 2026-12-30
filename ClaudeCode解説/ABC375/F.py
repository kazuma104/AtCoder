import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Q = data[:3]
    roads = [(data[i] - 1, data[i + 1] - 1, data[i + 2]) for i in range(3, 3 + 3 * M, 3)]
    p = 3 + 3 * M
    queries = []
    closed = [False] * M
    for _ in range(Q):
        if data[p] == 1:
            queries.append((data[p + 1] - 1, -1))
            closed[data[p + 1] - 1] = True
            p += 2
        else:
            queries.append((data[p + 1] - 1, data[p + 2] - 1))
            p += 3
    INF = 1 << 50
    D = np.full((N, N), INF, dtype=np.int64)
    D[np.arange(N), np.arange(N)] = 0
    for i, (a, b, c) in enumerate(roads):
        if not closed[i]:
            D[a, b] = D[b, a] = c
    for k in range(N):
        np.minimum(D, D[:, k:k + 1] + D[k:k + 1], out=D)
    out = []
    for x, y in reversed(queries):
        if y < 0:
            a, b, c = roads[x]
            one = D[:, a:a + 1] + (D[b:b + 1] + c)
            two = D[:, b:b + 1] + (D[a:a + 1] + c)
            np.minimum(D, one, out=D)
            np.minimum(D, two, out=D)
        else:
            d = D.item(x, y)
            out.append(d if d < INF else -1)
    print("\n".join(map(str, reversed(out))))


main()
