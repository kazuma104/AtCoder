S = input()
word = "chokudai"
MOD = 10**9 + 7
dp = [1] + [0] * 8
for c in S:
    for j in range(8):
        if word[j] == c:
            dp[j + 1] = (dp[j + 1] + dp[j]) % MOD
print(dp[8])
