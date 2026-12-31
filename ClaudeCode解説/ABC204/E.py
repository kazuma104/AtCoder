import sys
from heapq import heappush, heappop
from math import isqrt
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b, c, d = map(int, input().split())
    best = isqrt(d)  # 出発に一番よい時刻の目安
    graph[a].append((b, c, d, best))
    graph[b].append((a, c, d, best))

INF = 10**18
dist = [INF] * (N + 1)
dist[1] = 0
heap = [(0, 1)]
while heap:
    now, v = heappop(heap)
    if now > dist[v]:
        continue
    for to, c, d, best in graph[v]:
        arrive = now + c + d // (now + 1)
        for t in range(max(now, best - 3), best + 3):
            arrive = min(arrive, t + c + d // (t + 1))
        if arrive < dist[to]:
            dist[to] = arrive
            heappush(heap, (arrive, to))
print(dist[N] if dist[N] < INF else -1)
