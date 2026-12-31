import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    A = [0] + data[2:2 + N]
    graph = [[] for _ in range(N + 1)]
    for i in range(2 + N, 3 * N, 2):
        u, v = data[i], data[i + 1]
        graph[u].append(v)
        graph[v].append(u)
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    LOW = -(1 << 60)
    W = K + 1
    # dp[v] の 0 〜 K: 道に入っていない、W 〜: 子へ 0 本、2W 〜: 1 本、3W 〜: 2 本
    dp = [None] * (N + 1)
    for v in range(1, N + 1):
        now = [LOW] * (4 * W)
        now[0] = 0
        now[W + 1] = A[v]
        dp[v] = now
    for v in reversed(order):
        now = dp[v]
        p = parent[v]
        if p == 0:
            print(max(now))
            return
        up = dp[p]
        new = [LOW] * (4 * W)
        for j in range(W):
            x = max(max(now[j], now[W + j]), max(now[2 * W + j], now[3 * W + j]))
            y = max(now[W + j], now[2 * W + j])
            if x >= 0:  # つながない
                for s in range(0, 4 * W, W):
                    for k in range(W - j):
                        z = up[s + k] + x
                        if z > new[s + k + j]:
                            new[s + k + j] = z
            if y >= 0:  # つなぐ
                for s in (W, 2 * W):
                    for k in range(1, W - j + 1):
                        if k <= K:
                            z = up[s + k] + y
                            if z > new[s + W + k + j - 1]:
                                new[s + W + k + j - 1] = z
        dp[p] = new
        dp[v] = None


main()
