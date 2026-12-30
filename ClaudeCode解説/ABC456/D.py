MOD = 998244353
dp = {"a": 0, "b": 0, "c": 0}
total = 0
for c in input():
    new = 1 + total - dp[c]
    dp[c] = (dp[c] + new) % MOD
    total = (total + new) % MOD
print(total)
