import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N, M = data[p], data[p + 1]
        p += 2
        U, V, C = data[p:p + 3 * M:3], data[p + 1:p + 3 * M:3], data[p + 2:p + 3 * M:3]
        p += 3 * M
        dp = [0] * (N + 1)
        wait = []  # 同じ重みの辺の結果
        before = 0
        for i in sorted(range(M), key=C.__getitem__):
            u, v, c = U[i], V[i], C[i]
            if c != before:
                for w, x in wait:
                    if x > dp[w]:
                        dp[w] = x
                wait = []
                before = c
            wait.append((v, dp[u] + c))
            wait.append((u, dp[v] + c))
        for w, x in wait:
            dp[w] = max(dp[w], x)
        print(max(dp))


main()
