import sys
input = sys.stdin.readline

N = int(input())
edges = []
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    edges.append((a, b))
    graph[a].append(b)
    graph[b].append(a)

parent = [0] * (N + 1)
order = [1]
for v in order:
    for to in graph[v]:
        if to != parent[v]:
            parent[to] = v
            order.append(to)

value = [0] * (N + 1)
for _ in range(int(input())):
    t, e, x = map(int, input().split())
    a, b = edges[e - 1]
    if t == 2:
        a, b = b, a
    # a の側に足す
    if parent[a] == b:  # a が子
        value[a] += x
    else:  # b が子なので、全体に足して b の部分木から引く
        value[1] += x
        value[b] -= x

for v in order[1:]:
    value[v] += value[parent[v]]
print("\n".join(map(str, value[1:])))
