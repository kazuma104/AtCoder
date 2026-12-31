import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v, w = map(int, input().split())
    graph[u].append((v, w))
    graph[v].append((u, w))

color = [-1] * (N + 1)
color[1] = 0
stack = [1]
while stack:
    v = stack.pop()
    for u, w in graph[v]:
        if color[u] == -1:
            color[u] = (color[v] + w) % 2
            stack.append(u)
print("\n".join(map(str, color[1:])))
