import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for i in range(N - 1):
    a, b = map(int, input().split())
    graph[a].append((b, i))
    graph[b].append((a, i))

color = [0] * (N - 1)
stack = [(1, 0, 0)]  # (頂点, 親, 親から来た辺の色)
while stack:
    v, parent, used = stack.pop()
    c = 0
    for u, i in graph[v]:
        if u == parent:
            continue
        c += 1
        if c == used:  # 親から来た辺の色は飛ばす
            c += 1
        color[i] = c
        stack.append((u, v, c))

print(max(len(g) for g in graph))
print("\n".join(map(str, color)))
