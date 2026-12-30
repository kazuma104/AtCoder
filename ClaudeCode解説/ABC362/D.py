import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, M = map(int, input().split())
A = [0] + list(map(int, input().split()))
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v, b = map(int, input().split())
    graph[u].append((v, b))
    graph[v].append((u, b))
INF = 1 << 60
dist = [INF] * (N + 1)
dist[1] = A[1]
heap = [(A[1], 1)]
while heap:
    d, v = heappop(heap)
    if d > dist[v]:
        continue
    for u, b in graph[v]:
        nd = d + b + A[u]
        if nd < dist[u]:
            dist[u] = nd
            heappush(heap, (nd, u))
print(*dist[2:])
