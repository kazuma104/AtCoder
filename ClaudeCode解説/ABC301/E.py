import sys
import numpy as np


def main():
    H, W, T = map(int, input().split())
    w = W + 2  # まわりを壁で囲む
    grid = "#" * w + "".join("#" + sys.stdin.readline().strip() + "#" for _ in range(H)) + "#" * w
    start, goal = grid.index("S"), grid.index("G")
    sweets = [i for i, c in enumerate(grid) if c == "o"]
    K = len(sweets)
    INF = 10**9

    def bfs(s):
        dist = [INF] * len(grid)
        dist[s] = 0
        queue = [s]
        for v in queue:
            d = dist[v] + 1
            for u in (v + 1, v - 1, v + w, v - w):
                if grid[u] != "#" and d < dist[u]:
                    dist[u] = d
                    queue.append(u)
        return dist

    first = bfs(start)
    if first[goal] > T:
        print(-1)
        return
    if K == 0:
        print(0)
        return
    d = np.zeros((K, K), dtype=np.int64)
    last = np.zeros(K, dtype=np.int64)
    for i, s in enumerate(sweets):
        dist = bfs(s)
        d[i] = [dist[t] for t in sweets]
        last[i] = dist[goal]
    dp = np.full((1 << K, K), INF, dtype=np.int64)
    for i, s in enumerate(sweets):
        dp[1 << i, i] = first[s]
    masks = np.arange(1 << K)
    size = sum(masks >> i & 1 for i in range(K))
    for k in range(2, K + 1):  # お菓子が k 個の集合
        group = masks[size == k]
        for j in range(K):
            m = group[group >> j & 1 == 1]
            dp[m, j] = (dp[m ^ (1 << j)] + d[:, j]).min(axis=1)
    ok = (dp + last).min(axis=1) <= T
    print(int(size[ok].max()) if ok.any() else 0)


main()
