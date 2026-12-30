import numpy as np

N, X, Y = map(int, input().split())
dp = np.full((N + 1, X + 1), Y + 1, dtype=np.int64)
dp[0, 0] = 0
for i in range(N):
    a, b = map(int, input().split())
    if a <= X:
        # 右側を先に計算するので、同じ料理を 2 回使うことはない
        dp[1:i + 2, a:] = np.minimum(dp[1:i + 2, a:], dp[:i + 1, :X + 1 - a] + b)
k = max(c for c in range(N + 1) if dp[c].min() <= Y)
print(min(N, k + 1))
