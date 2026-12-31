def main():
    N, K, C = map(int, input().split())
    MOD = 998244353
    dp = [0] * (N + 1)
    dp[1] = C % MOD
    for i in range(2, N + 1):
        one = dp[max(1, i - 1 - K + 2)]
        dp[i] = (2 * dp[i - 1] + (C - 2) * one) % MOD
    print(dp[N])


main()
