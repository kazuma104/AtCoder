import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

parent = [0] * (N + 1)
order = [1]
for v in order:
    for to in graph[v]:
        if to != parent[v]:
            parent[to] = v
            order.append(to)

count = [0] * (N + 1)  # 隣で余っている頂点の数
free = [False] * (N + 1)
for v in reversed(order):  # 下から上へ
    free[v] = count[v] == 0
    if free[v]:
        count[parent[v]] += 1

for v in order[1:]:  # 上から下へ
    p = parent[v]
    others = count[p] - (1 if free[v] else 0)  # v を除いた数
    if others == 0:  # 親が余っている
        count[v] += 1

print(count[1:].count(0))
