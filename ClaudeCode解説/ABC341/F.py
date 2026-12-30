import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    W = data[2 + 2 * M:2 + 2 * M + N]
    A = data[2 + 2 * M + N:]
    graph = [[] for _ in range(N)]
    for i in range(2, 2 + 2 * M, 2):
        u, v = data[i] - 1, data[i + 1] - 1
        graph[u].append(v)
        graph[v].append(u)
    f = [0] * N
    for x in sorted(range(N), key=lambda x: W[x]):
        dp = np.zeros(W[x], dtype=np.int64)  # dp[c] = 重み c 以下での最大
        for y in graph[x]:
            if W[y] < W[x]:
                w = W[y]
                dp[w:] = np.maximum(dp[w:], dp[:-w] + f[y])
        f[x] = 1 + int(dp[-1])
    print(sum(a * b for a, b in zip(A, f)))


main()
