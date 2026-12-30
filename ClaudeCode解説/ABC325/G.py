def main():
    S = input()
    K = int(input())
    n = len(S)
    dp = [[0] * (n + 1) for _ in range(n + 2)]
    for l in range(n - 1, -1, -1):
        for r in range(l + 1, n + 1):
            best = 1 + dp[l + 1][r]
            if S[l] == "o":
                for m in range(l + 1, r):
                    if S[m] == "f" and dp[l + 1][m] == 0:
                        x = dp[m + 1][r] - K
                        if x < best:
                            best = x if x > 0 else 0
            dp[l][r] = best
    print(dp[0][n])


main()
