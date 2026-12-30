from math import lcm

N, K = map(int, input().split())
MOD = 998244353
# dp[n] = 残りが n 人のとき、{LCM: 順列の数}
dp = [{} for _ in range(N + 1)]
dp[N][1] = 1
for n in range(N, 0, -1):
    ways = 1
    for c in range(1, n + 1):
        # 長さ c の輪を作る
        for l, x in dp[n].items():
            new = lcm(l, c)
            dp[n - c][new] = (dp[n - c].get(new, 0) + x * ways) % MOD
        ways *= n - c
print(sum(x * pow(l, K, MOD) for l, x in dp[0].items()) % MOD)
