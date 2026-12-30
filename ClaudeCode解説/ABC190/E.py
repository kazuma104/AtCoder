import sys
import numpy as np
input = sys.stdin.readline

N, M = map(int, input().split())
graph = [[] for _ in range(N + 1)]
for _ in range(M):
    a, b = map(int, input().split())
    graph[a].append(b)
    graph[b].append(a)
K = int(input())
C = list(map(int, input().split()))

INF = 10**9
cost = np.full((K, K), INF, dtype=np.int64)
for i, start in enumerate(C):
    dist = [INF] * (N + 1)
    dist[start] = 0
    queue = [start]
    for v in queue:
        d = dist[v] + 1
        for to in graph[v]:
            if dist[to] == INF:
                dist[to] = d
                queue.append(to)
    cost[i] = [dist[c] for c in C]

dp = np.full((1 << K, K), INF, dtype=np.int64)
for i in range(K):
    dp[1 << i, i] = 1
masks = np.arange(1 << K)
size = sum((masks >> i) & 1 for i in range(K))
for k in range(2, K + 1):
    group = masks[size == k]
    for j in range(K):
        s = group[(group >> j) & 1 == 1]  # 最後に j を加えた集合
        dp[s, j] = (dp[s ^ (1 << j)] + cost[:, j]).min(axis=1)
best = int(dp[-1].min())
print(best if best < INF else -1)
