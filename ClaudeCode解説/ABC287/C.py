import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
seen = [False] * (N + 1)
seen[1] = True
queue = [1]
for v in queue:
    for u in graph[v]:
        if not seen[u]:
            seen[u] = True
            queue.append(u)
ok = M == N - 1 and len(queue) == N and all(len(g) <= 2 for g in graph)
print("Yes" if ok else "No")
