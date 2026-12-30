import sys
from collections import deque
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
S, T = map(int, input().split())

dist = [[-1] * 3 for _ in range(N + 1)]
dist[S][0] = 0
queue = deque([(S, 0)])
while queue:
    v, r = queue.popleft()
    nr = (r + 1) % 3
    for u in graph[v]:
        if dist[u][nr] == -1:
            dist[u][nr] = dist[v][r] + 1
            queue.append((u, nr))

print(dist[T][0] // 3 if dist[T][0] != -1 else -1)
