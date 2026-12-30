import numpy as np

N, X = map(int, input().split())
A = list(map(int, input().split()))
MINUS = -10**12
best = 10**19
for k in range(1, N + 1):
    dp = np.full((k + 1, k), MINUS, dtype=np.int64)
    dp[0, 0] = 0
    for a in A:
        # 余り r に a を足すと、余りは (r + a) % k に移る
        moved = np.roll(dp[:-1], a % k, axis=1) + a
        dp[1:] = np.maximum(dp[1:], moved)
    total = int(dp[k, X % k])
    if total > 0:
        best = min(best, (X - total) // k)
print(best)
