import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)

parent = [0] * (N + 1)
depth = [0] * (N + 1)
order = [1]
for v in order:
    for to in graph[v]:
        if to != parent[v]:
            parent[to] = v
            depth[to] = depth[v] + 1
            order.append(to)

size = [1] * (N + 1)
for v in reversed(order[1:]):
    size[parent[v]] += size[v]

ans = [0] * (N + 1)
ans[1] = sum(depth)
for v in order[1:]:
    ans[v] = ans[parent[v]] + N - 2 * size[v]
print("\n".join(map(str, ans[1:])))
