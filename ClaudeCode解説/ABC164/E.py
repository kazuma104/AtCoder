import sys
from heapq import heappush, heappop
input = sys.stdin.readline

N, M, S = map(int, input().split())
graph = [[] for _ in range(N)]
for _ in range(M):
    u, v, a, b = map(int, input().split())
    graph[u - 1].append((v - 1, a, b))
    graph[v - 1].append((u - 1, a, b))
exchange = [tuple(map(int, input().split())) for _ in range(N)]

MAX = 2500
INF = float("inf")
dist = [[INF] * (MAX + 1) for _ in range(N)]
S = min(S, MAX)
dist[0][S] = 0
answer = [None] * N
heap = [(0, 0, S)]  # (時間, 都市, 銀貨)
while heap:
    t, v, s = heappop(heap)
    if dist[v][s] < t:
        continue
    if answer[v] is None:  # 初めて着いた
        answer[v] = t
    c, d = exchange[v]
    ns = min(MAX, s + c)
    if t + d < dist[v][ns]:
        dist[v][ns] = t + d
        heappush(heap, (t + d, v, ns))
    for u, a, b in graph[v]:
        if s >= a and t + b < dist[u][s - a]:
            dist[u][s - a] = t + b
            heappush(heap, (t + b, u, s - a))
print("\n".join(map(str, answer[1:])))
