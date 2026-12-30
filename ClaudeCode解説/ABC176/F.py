import numpy as np

N = int(input())
A = [int(a) - 1 for a in input().split()]
MINUS = -10**6

dp = np.full((N, N), MINUS, dtype=np.int64)
dp[A[0], A[1]] = dp[A[1], A[0]] = 0
best = dp.max(axis=1)  # 片方が a のときの最大
bonus = 0  # 全体に足す得点

for i in range(2, 3 * N - 1, 3):
    x, y, z = A[i:i + 3]
    if x == y == z:
        bonus += 1
        continue
    whole = int(best.max())
    updates = []
    for keep, p, q in ((x, y, z), (y, z, x), (z, x, y)):
        # (a, keep) を残し、b と p と q を取り除く
        column = best.copy()
        if p == q:
            column = np.maximum(column, dp[:, p] + 1)
        updates.append((keep, column))
    # 新しい3枚のうち2枚 (p, q) を残し、a と b と r を取り除く
    pairs = [(p, q, max(whole, int(dp[r, r]) + 1)) for p, q, r in ((x, y, z), (y, z, x), (z, x, y))]

    for keep, column in updates:
        dp[:, keep] = np.maximum(dp[:, keep], column)
        dp[keep, :] = np.maximum(dp[keep, :], column)
        best = np.maximum(best, dp[:, keep])
        best[keep] = max(best[keep], dp[keep].max())
    for p, q, score in pairs:
        dp[p, q] = dp[q, p] = max(dp[p, q], score)
        best[p] = max(best[p], score)
        best[q] = max(best[q], score)

last = A[-1]
print(bonus + max(int(best.max()), int(dp[last, last]) + 1))
