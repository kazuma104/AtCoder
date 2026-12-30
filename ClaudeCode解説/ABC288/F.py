N = int(input())
X = input()
MOD = 998244353
total = 1  # dp[0] から今までの合計
now = 0
for c in X:
    now = (10 * now + int(c) * total) % MOD
    total = (total + now) % MOD
print(now)
