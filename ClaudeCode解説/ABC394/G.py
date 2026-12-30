import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W = data[0], data[1]
    n = H * W
    F = data[2:2 + n]
    edges = []  # 値 * 2^20 + 区画 * 2 + 向き、という 1 つの整数にする
    for v in range(n):
        if v % W + 1 < W:
            edges.append(min(F[v], F[v + 1]) << 20 | v << 1)
        if v + W < n:
            edges.append(min(F[v], F[v + W]) << 20 | v << 1 | 1)
    edges.sort(reverse=True)
    parent = list(range(n))
    size = [1] * n
    last = len(edges)
    when = [last] * n  # 親に付いたのは、何番目の辺か
    for i, e in enumerate(edges):
        v = (e & 1048575) >> 1
        u = v + (W if e & 1 else 1)
        while parent[v] != v:
            v = parent[v]
        while parent[u] != u:
            u = parent[u]
        if u != v:
            if size[u] > size[v]:
                u, v = v, u
            parent[u] = v
            size[v] += size[u]
            when[u] = i
    p = 2 + n
    out = []
    for q in range(p + 1, p + 1 + 6 * data[p], 6):
        a, b, y, c, d, z = data[q:q + 6]
        u, v = (a - 1) * W + b - 1, (c - 1) * W + d - 1
        x = y if y < z else z
        i = -1
        while u != v:
            if when[u] > when[v]:
                u, v = v, u
            i = when[u]
            u = parent[u]
        if i >= 0 and edges[i] >> 20 < x:
            x = edges[i] >> 20
        out.append(y + z - 2 * x)
    print("\n".join(map(str, out)))


main()
