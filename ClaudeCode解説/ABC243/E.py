import sys
import numpy as np
input = sys.stdin.readline

N, M = map(int, input().split())
INF = 10**15
D = np.full((N, N), INF)
edges = []
for _ in range(M):
    a, b, c = map(int, input().split())
    D[a - 1, b - 1] = D[b - 1, a - 1] = c
    edges.append((a - 1, b - 1, c))
for k in range(N):
    D = np.minimum(D, D[:, k, None] + D[k])
np.fill_diagonal(D, INF)  # a や b 自身を通る場合を除く

print(sum(int((D[a] + D[b]).min() <= c) for a, b, c in edges))
