import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [{} for _ in range(N)]  # 文字ごとの行き先
near = set()  # 辺でつながっている組
for _ in range(M):
    a, b, c = input().split()
    a, b = int(a) - 1, int(b) - 1
    graph[a].setdefault(c, set()).add(b)
    graph[b].setdefault(c, set()).add(a)
    near.add(a * N + b)
    near.add(b * N + a)

INF = float("inf")
dist = [-1] * (N * N)
start = N - 1  # 場所の組 (a, b) を a * N + b で表す
dist[start] = 0
queue = [start]
best = INF
for v in queue:
    a, b = divmod(v, N)
    d = dist[v]
    if 2 * d >= best:
        break
    if a == b:
        best = min(best, 2 * d)
    elif v in near:
        best = min(best, 2 * d + 1)
    for c, nexts in graph[a].items():
        if c in graph[b]:
            for x in nexts:
                for y in graph[b][c]:
                    to = x * N + y
                    if dist[to] < 0:
                        dist[to] = d + 1
                        queue.append(to)
print(best if best < INF else -1)
