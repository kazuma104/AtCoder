import numpy as np

N, T, L = map(int, input().split())
INF = 10**9
D = np.full((N, N), INF)
for t in range(1, T + 1):
    u, v = map(int, input().split())
    D[u - 1, v - 1] = t


def multiply(A, B):
    # A の行ごとに計算する
    return np.array([np.maximum(row[:, None], B).min(axis=0) for row in A])


now = np.full((1, N), INF)  # 頂点 1 から 0 本の辺で行く
now[0, 0] = 0
while L > 0:
    if L & 1:
        now = multiply(now, D)
    D = multiply(D, D)
    L >>= 1
print(*[x if x < INF else -1 for x in now[0].tolist()])
