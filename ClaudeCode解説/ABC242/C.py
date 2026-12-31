def main():
    N = int(input())
    MOD = 998244353
    dp = [0] + [1] * 9 + [0]
    for _ in range(N - 1):
        new = [0] * 11
        for d in range(1, 10):
            new[d] = (dp[d - 1] + dp[d] + dp[d + 1]) % MOD
        dp = new
    print(sum(dp) % MOD)


main()
