import numpy as np

N, K = map(int, input().split())
A = sorted(map(int, input().split()))
MOD = 998244353
dp = np.zeros(N + 1, dtype=np.int64)
dp[0] = 1
k = np.arange(N + 1)
same = 0  # 同じ数がもう何個入っているか
for i, a in enumerate(A):
    same = same + 1 if i > 0 and A[i - 1] == a else 0
    stay = 1 + k + same
    up = np.maximum(i - k - same, 0)
    new = dp * stay
    new[1:] += dp[:-1] * up[:-1]
    dp = new % MOD
print(int(dp[K]))
