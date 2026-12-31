import sys

data = list(map(int, sys.stdin.buffer.read().split()))
N, M = data[0], data[1]
graph = [[] for _ in range(N + 1)]
for i in range(2, 2 + 2 * M, 2):
    graph[data[i]].append(data[i + 1])
seen = [False] * (N + 1)
seen[1] = True
order = [1]
for v in order:
    for u in graph[v]:
        if not seen[u]:
            seen[u] = True
            order.append(u)
print(len(order))
