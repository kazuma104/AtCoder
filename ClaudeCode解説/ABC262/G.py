import numpy as np

N = int(input())
A = list(map(int, input().split()))
V = 51
dp = np.zeros((N + 1, N + 1, V, V), dtype=np.int64)
for l in range(N - 1, -1, -1):
    a = A[l]
    for r in range(l + 1, N + 1):
        now = dp[l + 1, r].copy()  # 捨てる
        before = dp[l + 1, l + 1:r + 1, :a + 1, a]  # m ごと、lo ごと
        after = dp[np.arange(l + 1, r + 1), r, a, a:]  # m ごと、hi ごと
        both = (before[:, :, None] + after[:, None, :]).max(axis=0) + 1
        now[:a + 1, a:] = np.maximum(now[:a + 1, a:], both)
        dp[l, r] = now
print(int(dp[0, N, 0, V - 1]))
