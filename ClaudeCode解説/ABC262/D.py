import numpy as np

N = int(input())
A = list(map(int, input().split()))
MOD = 998244353
ans = 0
for k in range(1, N + 1):
    dp = np.zeros((k + 1, k), dtype=np.int64)
    dp[0, 0] = 1
    for a in A:
        dp[1:] += np.roll(dp[:-1], a % k, axis=1)  # 余りを a だけずらす
        dp %= MOD
    ans += int(dp[k, 0])
print(ans % MOD)
