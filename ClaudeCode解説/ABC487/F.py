import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    for i in range(2, 2 * N, 2):
        graph[data[i]].append(data[i + 1])
        graph[data[i + 1]].append(data[i])
    C = [0] + data[2 * N:]
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    outside = [0] * (N + 1)
    inside = [0] * (N + 1)
    for v in reversed(order):
        base = 0
        gain = []
        for u in graph[v]:
            if u != parent[v]:
                base += inside[u]
                gain.append(inside[u] - outside[u])
        gain.sort(reverse=True)
        a, b = base, base + C[v]
        for x, g in enumerate(gain, 1):
            base -= g
            a = min(a, base + C[v] * ((x + K - 1) // K))
            b = min(b, base + C[v] * (x // K + 1))
        outside[v], inside[v] = a, b
    print(outside[1])


main()
