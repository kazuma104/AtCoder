import sys
input = sys.stdin.readline

N, K = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)
V = list(map(int, input().split()))
need = [0] * (N + 1)
for v in V:
    need[v] = 1
root = V[0]
parent = [0] * (N + 1)
order = [root]
for v in order:
    for u in graph[v]:
        if u != parent[v]:
            parent[u] = v
            order.append(u)
for v in reversed(order):
    if need[v]:
        need[parent[v]] = 1
print(sum(need[1:]))
