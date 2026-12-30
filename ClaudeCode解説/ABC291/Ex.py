import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        a, b = data[i], data[i + 1]
        graph[a].append(b)
        graph[b].append(a)
    ans = [0] * (N + 1)
    removed = [False] * (N + 1)
    size = [0] * (N + 1)
    parent = [0] * (N + 1)
    tasks = [(1, -1)]  # (かたまりの中の頂点, R での親)
    while tasks:
        s, p = tasks.pop()
        parent[s] = 0
        order = [s]
        for v in order:
            size[v] = 1
            for u in graph[v]:
                if u != parent[v] and not removed[u]:
                    parent[u] = v
                    order.append(u)
        n = len(order)
        # 後ろから見て、部分木の大きさが初めて半分以上になる頂点が重心
        for v in reversed(order):
            if 2 * size[v] >= n:
                break
            size[parent[v]] += size[v]
        ans[v] = p
        removed[v] = True
        for u in graph[v]:
            if not removed[u]:
                tasks.append((u, v))
    print(*ans[1:])


main()
