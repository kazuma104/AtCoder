import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b, c = map(int, input().split())
    graph[a].append((b, c))


def walk(start):
    dist = {}  # 決まった距離
    heap = []
    for to, c in graph[start]:  # 最初の1歩
        heappush(heap, (c, to))
    while heap:
        d, v = heappop(heap)
        if v == start:
            return d
        if v in dist:
            continue
        dist[v] = d
        for to, c in graph[v]:
            if to not in dist:
                heappush(heap, (d + c, to))
    return -1


for start in range(1, N + 1):
    print(walk(start))
