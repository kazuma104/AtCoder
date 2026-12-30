def main():
    N, M, K = map(int, input().split())
    MOD = 998244353
    inv = pow(M, MOD - 2, MOD)
    dp = [0] * (N + 1)
    dp[0] = 1
    for _ in range(K):
        new = [0] * (N + 1)
        new[N] = dp[N]
        for x in range(N):
            if dp[x] == 0:
                continue
            p = dp[x] * inv % MOD
            for y in range(x + 1, x + M + 1):
                if y > N:
                    y = 2 * N - y
                new[y] += p
        dp = [v % MOD for v in new]
    print(dp[N])


main()
