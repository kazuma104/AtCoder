import numpy as np

N, M = map(int, input().split())
S = list(map(int, input().split()))
T = np.array(input().split(), dtype=np.int64)
MOD = 10**9 + 7

dp = np.ones(M + 1, dtype=np.int64)  # 空同士の 1 通り
for s in S:
    # T[j'] = s の場所だけ、1つ前の値を足していく
    added = np.cumsum(np.where(T == s, dp[:-1], 0))
    dp[1:] += added
    dp %= MOD
print(int(dp[-1]))
