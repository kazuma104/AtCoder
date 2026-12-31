N, M = map(int, input().split())
have = [[0] * N for _ in range(N)]
for _ in range(M):
    a, b = map(int, input().split())
    have[a - 1][b - 1] = have[b - 1][a - 1] = 1
degree = [0] * N
best = 0  # 今のグラフと、両方にある辺の数の最大


def dfs(v, start, common):  # v と結ぶ相手は、start 以後から選ぶ
    global best
    while v < N and degree[v] == 2:
        v += 1
        start = v + 1
    if v == N:
        best = max(best, common)
        return
    for u in range(start, N):
        if degree[u] < 2:
            degree[u] += 1
            degree[v] += 1
            dfs(v, u + 1, common + have[v][u])
            degree[u] -= 1
            degree[v] -= 1


dfs(0, 1, 0)
print(M + N - 2 * best)
