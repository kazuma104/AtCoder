import sys
input = sys.stdin.readline

N = int(input())
robots = sorted(tuple(map(int, input().split())) for _ in range(N))
MOD = 998244353

next_robot = [0] * N
dp = [0] * N + [1]
for i in range(N - 1, -1, -1):
    x, d = robots[i]
    j = i + 1
    while j < N and robots[j][0] < x + d:  # j も動く
        j = next_robot[j]
    next_robot[i] = j
    dp[i] = (dp[i + 1] + dp[j]) % MOD
print(dp[0])
