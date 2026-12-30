import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    leaf = next(v for v in range(1, N + 1) if len(graph[v]) == 1)
    dist = [-1] * (N + 1)
    dist[leaf] = 0
    queue = [leaf]
    levels = []
    for v in queue:
        if dist[v] % 3 == 1:
            levels.append(len(graph[v]))
        for u in graph[v]:
            if dist[u] < 0:
                dist[u] = dist[v] + 1
                queue.append(u)
    print(*sorted(levels))


main()
