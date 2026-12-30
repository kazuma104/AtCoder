import numpy as np

N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))
MOD = 998244353
MAX = 5000

dp = np.zeros(MAX + 1, dtype=np.int64)
dp[0] = 1
ans = 0
for a, b in sorted(zip(A, B)):
    if a >= b:
        ans += int(dp[:a - b + 1].sum())
    new = dp.copy()
    new[b:] += dp[:MAX + 1 - b]
    dp = new % MOD
print(ans % MOD)
