from collections import deque

N = int(input())
a, b = map(int, input().split())
M = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    x, y = map(int, input().split())
    graph[x].append(y)
    graph[y].append(x)

MOD = 10**9 + 7
dist = [-1] * (N + 1)
ways = [0] * (N + 1)
dist[a] = 0
ways[a] = 1
queue = deque([a])
while queue:
    v = queue.popleft()
    for u in graph[v]:
        if dist[u] == -1:
            dist[u] = dist[v] + 1
            queue.append(u)
        if dist[u] == dist[v] + 1:
            ways[u] = (ways[u] + ways[v]) % MOD
print(ways[b])
