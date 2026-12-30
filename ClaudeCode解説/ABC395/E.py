import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, X = data[:3]
    # 頂点 v の元の向きは 2v、逆向きは 2v+1
    graph = [[] for _ in range(2 * N)]
    for u, v in zip(data[3::2], data[4::2]):
        u -= 1
        v -= 1
        graph[2 * u].append(2 * v)
        graph[2 * v + 1].append(2 * u + 1)
    INF = 1 << 60
    dist = [INF] * (2 * N)
    dist[0] = 0
    heap = [(0, 0)]
    while heap:
        d, v = heappop(heap)
        if d > dist[v]:
            continue
        if v >> 1 == N - 1:
            print(d)
            return
        for u in graph[v]:
            if d + 1 < dist[u]:
                dist[u] = d + 1
                heappush(heap, (d + 1, u))
        u = v ^ 1
        if d + X < dist[u]:
            dist[u] = d + X
            heappush(heap, (d + X, u))


main()
