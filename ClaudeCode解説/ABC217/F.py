N, M = map(int, input().split())
SIZE = 2 * N
MOD = 998244353
friend = [[False] * SIZE for _ in range(SIZE)]
for _ in range(M):
    a, b = map(int, input().split())
    friend[a - 1][b - 1] = True

comb = [[1] * (N + 1) for _ in range(N + 1)]
for i in range(1, N + 1):
    for j in range(1, i):
        comb[i][j] = (comb[i - 1][j - 1] + comb[i - 1][j]) % MOD

dp = [[0] * (SIZE + 1) for _ in range(SIZE + 1)]
for i in range(SIZE + 1):
    dp[i][i] = 1  # 誰もいない
for length in range(2, SIZE + 1, 2):
    for l in range(SIZE - length + 1):
        r = l + length
        total = 0
        for k in range(l + 1, r, 2):  # l の相手
            if friend[l][k]:
                pairs = (k - l + 1) // 2
                ways = dp[l + 1][k] * dp[k + 1][r] % MOD
                total += ways * comb[length // 2][pairs]
        dp[l][r] = total % MOD
print(dp[0][SIZE])
