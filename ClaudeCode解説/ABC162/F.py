N = int(input())
A = [0] + list(map(int, input().split()))

dp = [0] * (N + 1)
odd = 0  # 奇数番目の合計
for i in range(1, N + 1):
    if i % 2 == 0:
        dp[i] = max(dp[i - 2] + A[i], odd)
    else:
        odd += A[i]
        dp[i] = max(dp[i - 2] + A[i], dp[i - 1]) if i > 1 else 0
print(dp[N])
