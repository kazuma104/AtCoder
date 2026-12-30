import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a - 1].append(b - 1)

ans = 0
for start in range(N):
    seen = {start}
    queue = [start]
    for v in queue:
        for to in graph[v]:
            if to not in seen:
                seen.add(to)
                queue.append(to)
    ans += len(queue)
print(ans)
