import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

parent = [0] * (N + 1)
L = [N + 1] * (N + 1)
R = [0] * (N + 1)
order = []
stack = [1]
leaves = 0
while stack:  # 深さ優先探索の順に並べる
    v = stack.pop()
    order.append(v)
    children = 0
    for to in graph[v]:
        if to != parent[v]:
            parent[to] = v
            stack.append(to)
            children += 1
    if children == 0:
        leaves += 1
        L[v] = R[v] = leaves

for v in reversed(order):  # 葉から根へ
    p = parent[v]
    L[p] = min(L[p], L[v])
    R[p] = max(R[p], R[v])
for v in range(1, N + 1):
    print(L[v], R[v])
