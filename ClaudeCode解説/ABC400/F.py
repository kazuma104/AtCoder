import numpy as np

N = int(input())
C = np.array(input().split(), dtype=np.int64) - 1
X = np.array(input().split(), dtype=np.int64)
C = np.concatenate((C, C))  # 2 周分
cost = X[C]
INF = 1 << 60
# F[n][l] = f[l, l+n)、G[n][l] = g[l, l+n)
F = np.full((N + 1, 2 * N), INF, dtype=np.int64)
G = np.full((N + 1, 2 * N), INF, dtype=np.int64)
F[0] = 0
G[1] = 1
F[1] = 1 + cost
for n in range(2, N + 1):
    L = 2 * N - n + 1  # 始まりの個数
    best = np.full(L, INF, dtype=np.int64)
    for k in range(1, n):  # m = l + k
        value = G[k, :L] + F[n - 1 - k, k:k + L]
        value += n - k
        np.minimum(best, value, out=best)
    same = C[:L] == C[n - 1:n - 1 + L]
    G[n, :L] = np.where(same, np.minimum(best, INF), INF)
    best = G[n, :L].copy()
    for k in range(1, n):
        np.minimum(best, G[k, :L] + F[n - k, k:k + L], out=best)
    F[n, :L] = np.minimum(best + cost[:L], INF)
print(F[N, :N].min())
