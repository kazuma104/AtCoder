import sys
input = sys.stdin.readline

N, Q = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)

depth = [-1] * (N + 1)
depth[1] = 0
stack = [1]
while stack:
    v = stack.pop()
    for to in graph[v]:
        if depth[to] < 0:
            depth[to] = depth[v] + 1
            stack.append(to)

for _ in range(Q):
    c, d = map(int, input().split())
    print("Town" if (depth[c] + depth[d]) % 2 == 0 else "Road")
