n, k = map(int, input().split())
MOD = 10**9 + 7

# dp[j][x] = 残りが j 個ずつで、奇妙さの合計が x の場合の数
dp = [[0] * (k + 1) for _ in range(n + 2)]
dp[0][0] = 1
for _ in range(n):
    new = [[0] * (k + 1) for _ in range(n + 2)]
    for j in range(n + 1):
        for x in range(k + 1):
            now = dp[j][x]
            if now == 0:
                continue
            for nj, ways in ((j, 2 * j + 1), (j - 1, j * j), (j + 1, 1)):
                nx = x + 2 * nj
                if ways > 0 and nx <= k:
                    new[nj][nx] = (new[nj][nx] + now * ways) % MOD
    dp = new
print(dp[0][k])
