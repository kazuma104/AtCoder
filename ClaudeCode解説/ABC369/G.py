import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v, l = map(int, input().split())
    graph[u].append((v, l))
    graph[v].append((u, l))
parent = [0] * (N + 1)
up = [0] * (N + 1)  # 親との間の長さ
order = [1]
for v in order:
    for u, l in graph[v]:
        if u != parent[v]:
            parent[u] = v
            up[u] = l
            order.append(u)
deep = [0] * (N + 1)  # v から下にのびる、一番長い道
paths = []
for v in reversed(order[1:]):
    p = parent[v]
    x = deep[v] + up[v]
    if x > deep[p]:
        deep[p], x = x, deep[p]
    if x > 0:  # 短い方は、ここで終わる道
        paths.append(x)
paths.append(deep[1])
paths.sort(reverse=True)
total = 0
for k in range(N):
    if k < len(paths):
        total += 2 * paths[k]
    print(total)
