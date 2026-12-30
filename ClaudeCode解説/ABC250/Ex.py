import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    graph = [[] for _ in range(N + 1)]
    edges = []
    pos = 3
    for _ in range(M):
        a, b, c = data[pos:pos + 3]
        pos += 3
        graph[a].append((b, c))
        graph[b].append((a, c))
        edges.append((a, b, c))

    INF = 10**18
    dist = [INF] * (N + 1)
    owner = [0] * (N + 1)
    heap = []
    for v in range(1, K + 1):
        dist[v] = 0
        owner[v] = v
        heap.append((0, v))
    while heap:
        d, v = heappop(heap)
        if d > dist[v]:
            continue
        for to, c in graph[v]:
            if d + c < dist[to]:
                dist[to] = d + c
                owner[to] = owner[v]
                heappush(heap, (d + c, to))

    roads = sorted((dist[a] + c + dist[b], owner[a], owner[b]) for a, b, c in edges)
    parent = list(range(N + 1))

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    Q = data[pos]
    pos += 1
    k = 0
    for _ in range(Q):
        x, y, t = data[pos:pos + 3]
        pos += 3
        while k < M and roads[k][0] <= t:
            parent[find(roads[k][1])] = find(roads[k][2])
            k += 1
        print("Yes" if find(x) == find(y) else "No")


main()
