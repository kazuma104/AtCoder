N, K, D = map(int, input().split())
A = list(map(int, input().split()))
dp = [[-1] * D for _ in range(K + 1)]  # -1 は、できないこと
dp[0][0] = 0
for a in A:
    for c in range(K - 1, -1, -1):
        for r in range(D):
            if dp[c][r] >= 0:
                x = dp[c][r] + a
                if x > dp[c + 1][x % D]:
                    dp[c + 1][x % D] = x
print(dp[K][0])
