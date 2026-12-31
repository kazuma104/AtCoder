from itertools import combinations

N, M = map(int, input().split())
g = [[False] * N for _ in range(N)]
for _ in range(M):
    u, v = map(int, input().split())
    g[u - 1][v - 1] = g[v - 1][u - 1] = True
print(sum(g[a][b] and g[b][c] and g[a][c] for a, b, c in combinations(range(N), 3)))
