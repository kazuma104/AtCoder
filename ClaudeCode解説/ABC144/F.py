import sys
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    s, t = map(int, input().split())
    graph[s].append(t)

E = [0.0] * (N + 1)
for v in range(N - 1, 0, -1):
    E[v] = 1 + sum(E[u] for u in graph[v]) / len(graph[v])

P = [0.0] * (N + 1)  # 訪れる確率
P[1] = 1.0
for v in range(1, N):
    for u in graph[v]:
        P[u] += P[v] / len(graph[v])

change = 0.0  # 期待値の変化（マイナスほどよい）
for v in range(1, N):
    if len(graph[v]) >= 2:
        costs = [E[u] for u in graph[v]]
        new = 1 + (sum(costs) - max(costs)) / (len(costs) - 1)
        change = min(change, P[v] * (new - E[v]))
print(E[1] + change)
