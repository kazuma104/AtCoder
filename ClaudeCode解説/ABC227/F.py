def main():
    H, W, K = map(int, input().split())
    A = [list(map(int, input().split())) for _ in range(H)]
    best = 10**18
    for x in {a for row in A for a in row}:
        INF = 10**18
        dp = [INF] * W
        dp[0] = 0
        for row in A:
            left = INF
            for j in range(W):
                left = min(left, dp[j]) + max(row[j] - x, 0)
                dp[j] = left
        best = min(best, dp[-1] + K * x)
    print(best)


main()
