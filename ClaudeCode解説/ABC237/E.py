import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, M = map(int, input().split())
H = [0] + list(map(int, input().split()))
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

INF = 10**18
dist = [INF] * (N + 1)  # 上った標高差の合計の最小
dist[1] = 0
heap = [(0, 1)]
while heap:
    d, v = heappop(heap)
    if d > dist[v]:
        continue
    for to in graph[v]:
        new = d + max(0, H[to] - H[v])
        if new < dist[to]:
            dist[to] = new
            heappush(heap, (new, to))
print(max(H[1] - H[v] - dist[v] for v in range(1, N + 1)))
