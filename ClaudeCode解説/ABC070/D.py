import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b, c = map(int, input().split())
    graph[a].append((b, c))
    graph[b].append((a, c))
Q, K = map(int, input().split())

# K からの距離を求める
dist = [-1] * (N + 1)
dist[K] = 0
stack = [K]
while stack:
    v = stack.pop()
    for u, c in graph[v]:
        if dist[u] == -1:
            dist[u] = dist[v] + c
            stack.append(u)

for _ in range(Q):
    x, y = map(int, input().split())
    print(dist[x] + dist[y])
