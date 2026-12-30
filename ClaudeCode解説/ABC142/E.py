import sys
input = sys.stdin.readline

N, M = map(int, input().split())
INF = float("inf")
dp = [INF] * (1 << N)
dp[0] = 0
for _ in range(M):
    a, b = map(int, input().split())
    key = sum(1 << (int(c) - 1) for c in input().split())
    for state in range(1 << N):
        if dp[state] + a < dp[state | key]:
            dp[state | key] = dp[state] + a
print(dp[-1] if dp[-1] != INF else -1)
