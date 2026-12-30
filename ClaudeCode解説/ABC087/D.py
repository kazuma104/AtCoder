import sys
input = sys.stdin.readline

N, M = map(int, input().split())
info = [tuple(map(int, input().split())) for _ in range(M)]
graph = [[] for _ in range(N + 1)]
for L, R, D in info:
    graph[L].append((R, D))
    graph[R].append((L, -D))

x = [None] * (N + 1)
for start in range(1, N + 1):
    if x[start] is None:
        x[start] = 0  # グループの基準
        stack = [start]
        while stack:
            v = stack.pop()
            for u, d in graph[v]:
                if x[u] is None:
                    x[u] = x[v] + d
                    stack.append(u)

print("Yes" if all(x[R] - x[L] == D for L, R, D in info) else "No")
