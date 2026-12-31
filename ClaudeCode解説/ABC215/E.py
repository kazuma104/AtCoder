N = int(input())
S = input()
MOD = 998244353
dp = [[0] * 10 for _ in range(1024)]  # dp[集合][最後の種類]
total = [0] * 1024  # 集合ごとの合計
total[0] = 1  # まだ何も出ていない
for char in S:
    c = ord(char) - ord("A")
    bit = 1 << c
    for s in range(1024):
        if s & bit:
            add = (dp[s][c] + total[s ^ bit]) % MOD
            dp[s][c] = (dp[s][c] + add) % MOD
            total[s] = (total[s] + add) % MOD
print((sum(total) - 1) % MOD)
