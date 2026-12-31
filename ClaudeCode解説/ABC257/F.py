import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
INF = 10**9


def bfs(start):
    dist = [INF] * (N + 1)
    dist[start] = 0
    queue = [start]
    for v in queue:
        for to in graph[v]:
            if dist[to] == INF:
                dist[to] = dist[v] + 1
                queue.append(to)
    return dist


a = bfs(1)
b = bfs(N)
ans = []
for i in range(1, N + 1):
    d = min(a[N], a[i] + b[0], a[0] + b[i])
    ans.append(d if d < INF else -1)
print(*ans)
