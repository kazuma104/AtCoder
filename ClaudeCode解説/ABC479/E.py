import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, N):
        a, b = data[2 * i - 1], data[2 * i]
        graph[a].append((b, i))
        graph[b].append((a, i))
    parent = [0] * (N + 1)
    edge = [0] * (N + 1)  # 親への辺の番号
    order = [1]
    for v in order:
        for u, i in graph[v]:
            if u != parent[v]:
                parent[u] = v
                edge[u] = i
                order.append(u)
    size = [1] * (N + 1)
    for v in reversed(order):
        size[parent[v]] += size[v]
    x = [0] * (N + 1)
    for v in order[1:]:
        if 2 * size[v] > N:
            x[v] = edge[v]
        else:
            x[1] += edge[v]
            x[v] = -edge[v]
    for v in order[1:]:
        x[v] += x[parent[v]]
    print(*x[1:])


main()
