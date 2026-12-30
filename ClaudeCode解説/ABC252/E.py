import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for i in range(1, M + 1):
    a, b, c = map(int, input().split())
    graph[a].append((b, c, i))
    graph[b].append((a, c, i))

INF = 10**18
dist = [INF] * (N + 1)
road = [0] * (N + 1)  # 最後に通った道の番号
dist[1] = 0
heap = [(0, 1)]
while heap:
    d, v = heappop(heap)
    if d > dist[v]:
        continue
    for to, c, i in graph[v]:
        if d + c < dist[to]:
            dist[to] = d + c
            road[to] = i
            heappush(heap, (d + c, to))
print(*road[2:])
