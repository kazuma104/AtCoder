import sys
input = sys.stdin.readline

N = int(input())
END = 10**5
gain = [None] * (END + 1)  # その時刻に出てくる (場所, 大きさ)
for _ in range(N):
    t, x, a = map(int, input().split())
    gain[t] = (x, a)
INF = 10**18
dp = [-INF] * 7  # 両側に余分を付けて、座標 x は x+1 番
dp[1] = 0
for t in range(1, END + 1):
    new = [-INF] * 7
    for x in range(1, 6):
        new[x] = max(dp[x - 1], dp[x], dp[x + 1])
    if gain[t]:
        x, a = gain[t]
        new[x + 1] += a
    dp = new
print(max(dp))
