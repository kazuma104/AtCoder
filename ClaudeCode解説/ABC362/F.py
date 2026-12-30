import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)


def dfs_order(root):  # 部分木が続けて並ぶ順番と、親
    parent = [0] * (N + 1)
    order = []
    stack = [root]
    while stack:
        v = stack.pop()
        order.append(v)
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                stack.append(u)
    return order, parent


order, parent = dfs_order(1)
size = [1] * (N + 1)
center = 1
for v in reversed(order):  # 子から見て、初めて半分以上になる頂点が重心
    if 2 * size[v] >= N:
        center = v
        break
    size[parent[v]] += size[v]
order, _ = dfs_order(center)
if N % 2 == 1:
    order = order[1:]
half = N // 2
for i in range(half):
    print(order[i], order[i + half])
