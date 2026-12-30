N = int(input())

amounts = [1]
for base in (6, 9):
    x = base
    while x <= N:
        amounts.append(x)
        x *= base

dp = [0] + [N] * N
for c in amounts:
    for x in range(c, N + 1):
        if dp[x - c] + 1 < dp[x]:
            dp[x] = dp[x - c] + 1
print(dp[N])
