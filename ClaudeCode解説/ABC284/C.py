N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
seen = [False] * (N + 1)
ans = 0
for s in range(1, N + 1):
    if seen[s]:
        continue
    ans += 1
    seen[s] = True
    stack = [s]
    while stack:
        v = stack.pop()
        for u in graph[v]:
            if not seen[u]:
                seen[u] = True
                stack.append(u)
print(ans)
