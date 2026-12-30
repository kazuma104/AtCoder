import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    MOD = 998244353
    parent = [0, 0] + data[3:2 + N]
    children = [[] for _ in range(N + 1)]
    depth = [0] * (N + 1)
    for v in range(2, N + 1):
        children[parent[v]].append(v)
        depth[v] = depth[parent[v]] + 1
    jump = [parent]
    while (1 << len(jump)) <= N:
        p = jump[-1]
        jump.append([p[p[v]] for v in range(N + 1)])

    def climb(v, k):
        i = 0
        while k:
            if k & 1:
                v = jump[i][v]
            k >>= 1
            i += 1
        return v

    down = [0] * (N + 1)
    up = [0] * (N + 1)
    cross = [0] * (N + 1)  # この部分木から、もう一方の子の部分木へ
    from_top = [0] * (N + 1)  # 親の頂点から、この部分木へ
    to_top = [0] * (N + 1)  # この部分木から、親の頂点へ
    for i in range(2 + N, 2 + N + 2 * M, 2):
        s, t = data[i], data[i + 1]
        a = climb(s, max(0, depth[s] - depth[t]))
        b = climb(t, max(0, depth[t] - depth[s]))
        if a == b:  # 片方がもう片方の先祖
            top = a
            if s == top:
                from_top[climb(t, depth[t] - depth[s] - 1)] += 1
            else:
                to_top[climb(s, depth[s] - depth[t] - 1)] += 1
        else:
            for p in reversed(jump):
                if p[a] != p[b]:
                    a, b = p[a], p[b]
            top = parent[a]
            cross[a] += 1
        up[s] += 1
        up[top] -= 1
        down[t] += 1
        down[top] -= 1
    for v in range(N, 1, -1):
        up[parent[v]] += up[v]
        down[parent[v]] += down[v]

    def shift(f, k):  # f[x + k]（はみ出した分は 0）
        g = np.zeros(K + 1, dtype=np.int64)
        if k <= K:
            g[:K + 1 - k] = f[k:]
        return g

    dp = [None] * (N + 1)
    for v in range(N, 0, -1):
        if len(children[v]) == 0:
            f = np.ones(K + 1, dtype=np.int64)
        elif len(children[v]) == 1:
            f = dp[children[v][0]]
            dp[children[v][0]] = None
        else:
            f = np.zeros(K + 1, dtype=np.int64)
            c, d = children[v]
            for a, b in ((c, d), (d, c)):
                if cross[b] == 0:
                    into = down[b] - cross[a] - from_top[b]  # v の外から b へ
                    out = up[a] - cross[a] - to_top[a]  # a から v の外へ
                    f += shift(dp[a], into) * shift(dp[b], out) % MOD
            f %= MOD
            dp[c] = dp[d] = None
        limit = K - max(up[v], down[v])  # x はここまで
        f[max(0, limit + 1):] = 0
        dp[v] = f
    print(int(dp[1][0]))


main()
