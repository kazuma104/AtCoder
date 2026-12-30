import numpy as np

N = int(input())
X, Y = map(int, input().split())
INF = 10**9
dp = np.full((X + 1, Y + 1), INF)
dp[0, 0] = 0
rows = np.arange(X + 1)
cols = np.arange(Y + 1)
for _ in range(N):
    a, b = map(int, input().split())
    before = dp[np.maximum(rows - a, 0)][:, np.maximum(cols - b, 0)]
    dp = np.minimum(dp, before + 1)
print(dp[X, Y] if dp[X, Y] < INF else -1)
