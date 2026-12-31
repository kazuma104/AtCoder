import sys
input = sys.stdin.readline

N = int(input())
graph = [[] for _ in range(N + 1)]
for _ in range(N - 1):
    u, v = map(int, input().split())
    graph[u].append(v)
    graph[v].append(u)
degree = [len(g) for g in graph]
seen = [False] * (N + 1)
ans = 0
for s in range(1, N + 1):
    if degree[s] != 3 or seen[s]:
        continue
    seen[s] = True
    queue = [s]
    count = 0  # 隣り合う次数 2 の頂点
    for v in queue:
        for u in graph[v]:
            if degree[u] == 2:
                count += 1
            elif degree[u] == 3 and not seen[u]:
                seen[u] = True
                queue.append(u)
    ans += count * (count - 1) // 2
print(ans)
