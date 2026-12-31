import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)
ok = all(len(g) == 2 for g in graph[1:])
if ok:
    seen = [False] * (N + 1)
    seen[1] = True
    queue = [1]
    for v in queue:
        for u in graph[v]:
            if not seen[u]:
                seen[u] = True
                queue.append(u)
    ok = len(queue) == N
print("Yes" if ok else "No")
