import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

value = [0] * (N + 1)
for _ in range(Q):
    p, x = map(int, input().split())
    value[p] += x

stack = [(1, 0)]  # (頂点, 親)
while stack:
    v, parent = stack.pop()
    for u in graph[v]:
        if u != parent:
            value[u] += value[v]
            stack.append((u, v))
print(*value[1:])
