import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
X = [0] + list(map(int, input().split()))
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

parent = [0] * (N + 1)
order = [1]
for v in order:
    for to in graph[v]:
        if to != parent[v]:
            parent[to] = v
            order.append(to)

top = [[x] for x in X]
for v in reversed(order):
    top[v].sort(reverse=True)
    del top[v][20:]
    p = parent[v]
    top[p] += top[v]

for _ in range(Q):
    v, k = map(int, input().split())
    print(top[v][k - 1])
