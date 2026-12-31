import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        a, b = data[i], data[i + 1]
        graph[a].append(b)
        graph[b].append(a)
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    order.reverse()
    INF = 100

    def possible(K):
        f0 = [1] * (N + 1)
        f1 = [INF] * (N + 1)
        f2 = [INF] * (N + 1)
        for v in order:
            a, b, c = f0[v], f1[v], f2[v]
            same = a if a < b else b
            other = (same if same < c else c) + 1
            if other > INF:
                return False
            if v == 1:
                return True
            p = parent[v]
            x, y, z = f0[p], f1[p], f2[p]
            # 違う色にする
            limit = K + 1 - other
            nx = (x if x > other else other) if x <= limit else INF
            ny = (y if y > other else other) if y <= limit else INF
            nz = (z if z > other else other) if z <= limit else INF
            # 同じ色にする
            limit = K + 1 - same
            if x <= limit:
                t = x if x > same else same
                if t < ny:
                    ny = t
            if y <= limit:
                t = y if y > same else same
                if t < nz:
                    nz = t
            f0[p], f1[p], f2[p] = nx, ny, nz

    low, high = 0, 50
    while high - low > 1:
        K = (low + high) // 2
        if possible(K):
            high = K
        else:
            low = K
    print(high)


main()
