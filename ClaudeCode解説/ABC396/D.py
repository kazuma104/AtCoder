N, M = map(int, input().split())
graph = [[] for _ in range(N)]
for _ in range(M):
    u, v, w = map(int, input().split())
    graph[u - 1].append((v - 1, w))
    graph[v - 1].append((u - 1, w))
best = 1 << 60
seen = [False] * N


def dfs(v, value):
    global best
    if v == N - 1:
        best = min(best, value)
        return
    seen[v] = True
    for u, w in graph[v]:
        if not seen[u]:
            dfs(u, value ^ w)
    seen[v] = False


dfs(0, 0)
print(best)
