import numpy as np

N = int(input())
H = list(map(int, input().split()))
MOD = 10**9 + 7

dp = np.array([1], dtype=np.int64)
for i in range(1, N):
    prefix = np.concatenate([[0], np.cumsum(dp)])  # prefix[j] = dp[0..j-1] の合計
    total = prefix[-1]
    if H[i - 1] > H[i]:  # 左の木を先に切る
        dp = prefix % MOD
    elif H[i - 1] < H[i]:  # 左の木を後に切る
        dp = (total - prefix) % MOD
    else:
        dp = np.full(i + 1, total % MOD)
print(int(dp.sum() % MOD))
