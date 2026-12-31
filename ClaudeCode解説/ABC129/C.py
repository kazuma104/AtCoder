import sys
input = sys.stdin.readline

N, M = map(int, input().split())
broken = {int(input()) for _ in range(M)}

dp = [0] * (N + 1)
dp[0] = 1
for i in range(1, N + 1):
    if i not in broken:
        dp[i] = dp[i - 1] + (dp[i - 2] if i >= 2 else 0)
        dp[i] %= 10**9 + 7
print(dp[N])
