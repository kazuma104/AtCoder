import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

MOD = 10**9 + 7
dist = [-1] * (N + 1)
ways = [0] * (N + 1)
dist[1] = 0
ways[1] = 1
queue = [1]
for v in queue:
    for to in graph[v]:
        if dist[to] < 0:
            dist[to] = dist[v] + 1
            queue.append(to)
        if dist[to] == dist[v] + 1:
            ways[to] = (ways[to] + ways[v]) % MOD
print(ways[N])
