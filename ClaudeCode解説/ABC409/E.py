import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    x = [0] + data[1:N + 1]
    graph = [[] for _ in range(N + 1)]
    for i in range(N + 1, 4 * N - 2, 3):
        u, v, w = data[i:i + 3]
        graph[u].append((v, w))
        graph[v].append((u, w))
    parent = [0] * (N + 1)
    weight = [0] * (N + 1)
    order = [1]
    for v in order:
        for u, w in graph[v]:
            if u != parent[v]:
                parent[u] = v
                weight[u] = w
                order.append(u)
    ans = 0
    for v in reversed(order):  # 葉の方から
        ans += abs(x[v]) * weight[v]
        x[parent[v]] += x[v]
    print(ans)


main()
