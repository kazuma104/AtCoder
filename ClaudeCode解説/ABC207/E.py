N = int(input())
P = [0]
for a in map(int, input().split()):
    P.append(P[-1] + a)
MOD = 10**9 + 7

dp = [1] + [0] * N  # 0 個に切る
ans = 0
for k in range(1, N + 1):
    total = [0] * k  # 余りごとの合計
    new = [0] * (N + 1)
    for i in range(k - 1, N + 1):
        r = P[i] % k
        new[i] = total[r]
        total[r] = (total[r] + dp[i]) % MOD
    dp = new
    ans += dp[N]
print(ans % MOD)
