import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        a, b = data[i], data[i + 1]
        graph[a].append(b)
        graph[b].append(a)
    sub = [0] + data[2 * N - 1:]  # 部分木の重みの合計
    total = sum(sub)
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    f = [0] * (N + 1)
    for v in reversed(order[1:]):
        sub[parent[v]] += sub[v]
        f[1] += sub[v]  # v の部分木の全部が、辺（v, 親）を 1 回通る
    for v in order[1:]:
        f[v] = f[parent[v]] + total - 2 * sub[v]
    print(min(f[1:]))


main()
