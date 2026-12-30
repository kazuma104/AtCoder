import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
out = []

# BFS の木（後で出力する）
seen = [False] * (N + 1)
seen[1] = True
queue = [1]
bfs = []
for v in queue:
    for to in graph[v]:
        if not seen[to]:
            seen[to] = True
            bfs.append(f"{v} {to}")
            queue.append(to)

# DFS の木
seen = [False] * (N + 1)
seen[1] = True
stack = [1]
while stack:
    v = stack[-1]
    if graph[v]:
        to = graph[v].pop()  # 次に調べる隣の頂点
        if not seen[to]:
            seen[to] = True
            out.append(f"{v} {to}")
            stack.append(to)
    else:
        stack.pop()
print("\n".join(out + bfs))
