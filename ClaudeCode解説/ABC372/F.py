import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, K = data[:3]
    MOD = 998244353
    X = [x - 1 for x in data[3::2]]
    Y = [y - 1 for y in data[4::2]]
    dp = [0] * N
    dp[0] = 1
    edges = range(M)
    values = [0] * M
    t = 0  # 頂点 v の値は、dp[(v - t) % N]
    for _ in range(K):
        for i in edges:
            values[i] = dp[X[i] - t]
        t += 1
        if t == N:
            t = 0
        for i in edges:
            p = Y[i] - t
            x = dp[p] + values[i]
            dp[p] = x - MOD if x >= MOD else x
    print(sum(dp) % MOD)


main()
