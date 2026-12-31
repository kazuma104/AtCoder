import sys
import numpy as np

MOD = 998244353


def multiply(f, g):
    if len(f) < len(g):
        f, g = g, f
    result = np.zeros(len(f) + len(g) - 1, dtype=np.int64)
    for i, x in enumerate(g.tolist()):  # 短い方でループ
        if x:
            result[i:i + len(f)] = (result[i:i + len(f)] + x * f) % MOD
    return result


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    graph = [[] for _ in range(N + 1)]
    for i in range(1, 2 * N - 1, 2):
        a, b = data[i], data[i + 1]
        graph[a].append(b)
        graph[b].append(a)
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    off = [np.array([1, 0], dtype=np.int64) for _ in range(N + 1)]
    on = [np.array([0, 1], dtype=np.int64) for _ in range(N + 1)]
    for v in reversed(order[1:]):  # 葉から順に、親へ合わせる
        p = parent[v]
        off[p] = multiply(off[p], (off[v] + on[v]) % MOD)
        joined = off[v].copy()
        joined[:-1] += on[v][1:]  # 親とつながって 1 個減る
        on[p] = multiply(on[p], joined % MOD)
        off[v] = on[v] = None
    ans = (off[1] + on[1]) % MOD
    print("\n".join(map(str, ans[1:].tolist())))


main()
