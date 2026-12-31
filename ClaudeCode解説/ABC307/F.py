import sys
from heapq import heappush, heappop


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    graph = [[] for _ in range(N + 1)]
    pos = 2
    for _ in range(M):
        u, v, w = data[pos:pos + 3]
        pos += 3
        graph[u].append((v, w))
        graph[v].append((u, w))
    K = data[pos]
    first = data[pos + 1:pos + 1 + K]
    pos += 1 + K
    X = data[pos + 1:]
    day = [-1] * (N + 1)
    border = []
    for v in first:
        day[v] = 0
    for v in first:
        for u, w in graph[v]:
            if day[u] < 0:
                heappush(border, (w, u))
    for i, x in enumerate(X, 1):
        heap = []
        while border and border[0][0] <= x:
            item = heappop(border)
            if day[item[1]] < 0:
                heappush(heap, item)
        new = []
        while heap:
            d, v = heappop(heap)
            if day[v] >= 0:
                continue
            day[v] = i
            new.append(v)
            for u, w in graph[v]:
                if day[u] < 0 and d + w <= x:
                    heappush(heap, (d + w, u))
        for v in new:
            for u, w in graph[v]:
                if day[u] < 0:
                    heappush(border, (w, u))
    print("\n".join(map(str, day[1:])))


main()
