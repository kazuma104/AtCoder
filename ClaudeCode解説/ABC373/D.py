import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v, w = map(int, input().split())
    graph[u].append((v, w))
    graph[v].append((u, -w))
x = [None] * (N + 1)
for s in range(1, N + 1):
    if x[s] is not None:
        continue
    x[s] = 0
    queue = [s]
    for v in queue:
        for u, w in graph[v]:
            if x[u] is None:
                x[u] = x[v] + w
                queue.append(u)
print(*x[1:])
