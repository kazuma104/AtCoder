import sys
input = sys.stdin.readline

MOD = 10**9 + 7
N, M = map(int, input().split())

last = [0] * (M + 1)  # last[f] = 味 f が最後に出た位置(1始まり)
# acc[i] = dp[0] + ... + dp[i-1]
acc = [0] * (N + 2)
acc[1] = 1  # dp[0] = 1
left = 0
dp = 1
for i in range(1, N + 1):
    f = int(input())
    left = max(left, last[f])
    last[f] = i
    dp = (acc[i] - acc[left]) % MOD  # dp[left] + ... + dp[i-1]
    acc[i + 1] = (acc[i] + dp) % MOD

print(dp)
