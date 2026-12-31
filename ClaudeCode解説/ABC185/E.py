N, M = map(int, input().split())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

dp = list(range(M + 1))  # A が 0 個のとき
for i in range(1, N + 1):
    new = [i]
    for j in range(1, M + 1):
        same = dp[j - 1] + (A[i - 1] != B[j - 1])
        new.append(min(dp[j] + 1, new[j - 1] + 1, same))
    dp = new
print(dp[M])
