import sys
import numpy as np
sys.setrecursionlimit(10000)


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, X = data[0], data[1]
    children = [[] for _ in range(N + 1)]
    for i in range(2, N + 1):
        children[data[i]].append(i)
    pos = N + 1
    beauty, weight, color = [0], [0], [0]
    for i in range(N):
        beauty.append(data[pos + 3 * i])
        weight.append(data[pos + 3 * i + 1])
        color.append(data[pos + 3 * i + 2])
    size = [1] * (N + 1)
    for v in range(N, 0, -1):
        for u in children[v]:
            size[v] += size[u]
        children[v].sort(key=lambda u: -size[u])
    NEG = -10**18
    ans = [None] * (N + 1)

    def f(v, dp, first):  # first = dp が最初の空のものか
        if children[v]:
            heavy = children[v][0]
            result = f(heavy, dp, first)
            for u in children[v][1:]:
                result = [f(u, result[0], False)[0], f(u, result[1], False)[1]]
        else:
            result = [dp, dp]
        c, w = color[v], weight[v]
        # v を残す場合
        keep = np.full(X + 1, NEG, dtype=np.int64)
        keep[w:] = result[1 - c][:X + 1 - w] + beauty[v]
        if first:
            ans[v] = int(keep[X])
        result = list(result)
        result[c] = np.maximum(result[c], keep)
        return result

    empty = np.zeros(X + 1, dtype=np.int64)
    for v in range(1, N + 1):
        if ans[v] is None:
            f(v, empty, True)
    print("\n".join(map(str, ans[1:])))


main()
