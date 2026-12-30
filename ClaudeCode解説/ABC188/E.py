import sys
input = sys.stdin.readline

N, M = map(int, input().split())
A = [0] + list(map(int, input().split()))
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    x, y = map(int, input().split())
    graph[x].append(y)

INF = float("inf")
cheapest = [INF] * (N + 1)
best = -INF
for i in range(1, N + 1):
    if cheapest[i] < INF:
        best = max(best, A[i] - cheapest[i])
    price = min(cheapest[i], A[i])
    for j in graph[i]:
        cheapest[j] = min(cheapest[j], price)
print(best)
