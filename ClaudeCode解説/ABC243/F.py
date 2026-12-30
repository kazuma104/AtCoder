def main():
    N, M, K = map(int, input().split())
    W = [int(input()) for _ in range(N)]
    MOD = 998244353
    fact = [1] * (K + 1)
    for i in range(1, K + 1):
        fact[i] = fact[i - 1] * i % MOD
    total = pow(sum(W), MOD - 2, MOD)

    dp = [[0] * (K + 1) for _ in range(M + 1)]
    dp[0][0] = 1
    for w in W:
        p = w * total % MOD
        weight = [pow(p, x, MOD) * pow(fact[x], MOD - 2, MOD) % MOD for x in range(K + 1)]
        for m in range(M, 0, -1):  # 大きい方から（同じ賞品を 2 回使わない）
            for k in range(K, 0, -1):
                for x in range(1, k + 1):
                    dp[m][k] += dp[m - 1][k - x] * weight[x]
                dp[m][k] %= MOD
    print(dp[M][K] * fact[K] % MOD)


main()
