import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, M = data[0], data[1]
    INF = 10**9
    W = np.full((N, N), INF, dtype=np.int64)
    for i in range(M):
        a, b, c = data[2 + 3 * i:5 + 3 * i]
        W[a - 1, b - 1] = W[b - 1, a - 1] = c
    best = INF

    def check(v, D):  # D = v を通らない最短距離
        nonlocal best
        w = W[v]
        order = np.argsort(w, kind="stable")[:3].tolist()
        x, y, z = order
        # third[a, b] = a, b 以外で一番安い辺
        third = np.full((N, N), w[x])
        third[x, :] = third[:, x] = w[y]
        third[x, y] = third[y, x] = w[z]
        total = D + w[:, None] + w[None, :] + third
        np.fill_diagonal(total, INF)
        best = min(best, int(total.min()))

    def use(D, l, r):  # 頂点 l 〜 r-1 を途中の点として使えるようにする
        D = D.copy()
        for k in range(l, r):
            np.minimum(D, D[:, k:k + 1] + D[k:k + 1, :], out=D)
        return D

    def solve(l, r, D):
        if r - l == 1:
            check(l, D)
            return
        m = (l + r) // 2
        solve(l, m, use(D, m, r))
        solve(m, r, use(D, l, m))

    solve(0, N, W)
    print(best if best < INF else -1)


main()
