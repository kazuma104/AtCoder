import sys
import heapq
input = sys.stdin.readline

N, M, T = map(int, input().split())
A = list(map(int, input().split()))
forward = [[] for _ in range(N)]
backward = [[] for _ in range(N)]  # 向きを逆にした道
for _ in range(M):
    a, b, c = map(int, input().split())
    forward[a - 1].append((b - 1, c))
    backward[b - 1].append((a - 1, c))


def dijkstra(graph):
    dist = [float("inf")] * N
    dist[0] = 0
    heap = [(0, 0)]
    while heap:
        d, v = heapq.heappop(heap)
        if d > dist[v]:
            continue
        for u, c in graph[v]:
            if d + c < dist[u]:
                dist[u] = d + c
                heapq.heappush(heap, (d + c, u))
    return dist


go = dijkstra(forward)
back = dijkstra(backward)
ans = 0
for i in range(N):
    stay = T - go[i] - back[i]  # 滞在できる時間
    if stay > 0:
        ans = max(ans, stay * A[i])
print(ans)
