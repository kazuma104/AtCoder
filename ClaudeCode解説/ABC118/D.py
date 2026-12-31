N, M = map(int, input().split())
A = sorted(map(int, input().split()), reverse=True)  # 大きい数字から
match = [0, 2, 5, 5, 4, 5, 6, 3, 7, 6]

NG = -10**9  # 作れないことを表す
dp = [NG] * (N + 1)
dp[0] = 0
for n in range(1, N + 1):
    for d in A:
        if n >= match[d]:
            dp[n] = max(dp[n], dp[n - match[d]] + 1)

ans = ""
n = N
while n > 0:
    for d in A:
        if n >= match[d] and dp[n] >= 0 and dp[n - match[d]] == dp[n] - 1:
            ans += str(d)
            n -= match[d]
            break
print(ans)
