def main():
    N, M = map(int, input().split())
    A = list(map(int, input().split()))
    INF = 10**18
    dp = [-INF] * (M + 1)
    dp[0] = 0
    for a in A:
        for j in range(M, 0, -1):
            x = dp[j - 1] + j * a
            if x > dp[j]:
                dp[j] = x
    print(dp[M])


main()
