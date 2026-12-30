import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, M, X, Y = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b, t, k = map(int, input().split())
    graph[a].append((b, t, k))
    graph[b].append((a, t, k))

INF = 10**18
dist = [INF] * (N + 1)
dist[X] = 0
heap = [(0, X)]
while heap:
    d, v = heappop(heap)
    if d > dist[v]:
        continue
    for to, t, k in graph[v]:
        arrive = (d + k - 1) // k * k + t
        if arrive < dist[to]:
            dist[to] = arrive
            heappush(heap, (arrive, to))
print(dist[Y] if dist[Y] < INF else -1)
