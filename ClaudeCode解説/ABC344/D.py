T = input()
N = int(input())
INF = 10**9
dp = [INF] * (len(T) + 1)
dp[0] = 0
for _ in range(N):
    words = input().split()[1:]
    new = dp[:]
    for s in words:
        for i in range(len(T)):
            if dp[i] < INF and T.startswith(s, i):
                j = i + len(s)
                new[j] = min(new[j], dp[i] + 1)
    dp = new
print(dp[len(T)] if dp[len(T)] < INF else -1)
