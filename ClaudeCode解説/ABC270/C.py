import sys
input = sys.stdin.readline

N, X, Y = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
parent = [0] * (N + 1)
parent[Y] = -1
queue = [Y]
for v in queue:
    for to in graph[v]:
        if parent[to] == 0:
            parent[to] = v
            queue.append(to)
path = []
v = X
while v != -1:
    path.append(v)
    v = parent[v]
print(*path)
