S = input()
MOD = 10**9 + 7

dp = [0] * 13
dp[0] = 1
for c in S:
    digits = range(10) if c == "?" else (int(c),)
    new = [0] * 13
    for r in range(13):
        for d in digits:
            new[(10 * r + d) % 13] += dp[r]
    dp = [x % MOD for x in new]
print(dp[5])
