N, K = map(int, input().split())
A = list(map(int, input().split()))
dp = [0] * (N + 1)
for n in range(1, N + 1):
    dp[n] = n - min(dp[n - a] for a in A if a <= n)
print(dp[N])
