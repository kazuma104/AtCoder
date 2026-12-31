import numpy as np

N, S = map(int, input().split())
A = list(map(int, input().split()))
MOD = 998244353

dp = np.zeros(S + 1, dtype=np.int64)
ans = 0
for a in A:
    dp[0] += 1  # L をここにする場合
    new = dp.copy()
    if a <= S:
        new[a:] += dp[:-a]
    dp = new % MOD
    ans += int(dp[S])  # R をここにする場合
print(ans % MOD)
