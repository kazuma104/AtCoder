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
    size = [1] * (N + 1)
    ans = N * (N - 1) * (N - 2) // 6
    for v in reversed(order):
        total = 0
        for u in graph[v]:
            if u != parent[v]:
                ans -= total * size[u]
                total += size[u]
        ans -= total * (N - 1 - total)
        size[v] = total + 1
    print(ans)


main()
