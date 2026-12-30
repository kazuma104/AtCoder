N = int(input())
ng = {int(input()) for _ in range(3)}

INF = float("inf")
dp = [INF] * (N + 4)  # dp[x] = x にするまでの最小回数
if N not in ng:
    dp[N] = 0

for x in range(N - 1, -1, -1):
    if x not in ng:
        dp[x] = min(dp[x + 1], dp[x + 2], dp[x + 3]) + 1

print("YES" if dp[0] <= 100 else "NO")
