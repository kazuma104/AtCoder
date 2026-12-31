import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Y = data[0], data[1], data[2]
    graph = [[] for _ in range(N + 1)]  # 0 が中継点
    for i in range(3, 3 + 3 * M, 3):
        u, v, t = data[i], data[i + 1], data[i + 2]
        graph[u].append((v, t))
        graph[v].append((u, t))
    for i, x in enumerate(data[3 + 3 * M:], 1):
        graph[i].append((0, x + Y))
        graph[0].append((i, x))
    INF = 1 << 60
    dist = [INF] * (N + 1)
    dist[1] = 0
    heap = [(0, 1)]
    while heap:
        d, v = heappop(heap)
        if d > dist[v]:
            continue
        for u, t in graph[v]:
            if d + t < dist[u]:
                dist[u] = d + t
                heappush(heap, (d + t, u))
    print(*dist[2:])


main()
