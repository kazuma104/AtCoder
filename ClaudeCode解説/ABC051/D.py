N, M = map(int, input().split())
edges = [tuple(map(int, input().split())) for _ in range(M)]

INF = 10**9
dist = [[INF] * (N + 1) for _ in range(N + 1)]
for i in range(1, N + 1):
    dist[i][i] = 0
for a, b, c in edges:
    dist[a][b] = dist[b][a] = c

for k in range(1, N + 1):
    for i in range(1, N + 1):
        for j in range(1, N + 1):
            dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j])

print(sum(1 for a, b, c in edges if dist[a][b] < c))
