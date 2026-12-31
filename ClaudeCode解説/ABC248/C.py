N, M, K = map(int, input().split())
MOD = 998244353
dp = [0] * (K + 1)
dp[0] = 1
for _ in range(N):
    new = [0] * (K + 1)
    for s in range(K + 1):
        if dp[s]:
            for a in range(1, min(M, K - s) + 1):
                new[s + a] += dp[s]
    dp = [x % MOD for x in new]
print(sum(dp) % MOD)
