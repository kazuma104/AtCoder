import numpy as np

H, W, K = map(int, input().split())
si, sj = map(int, input().split())
A = np.array([list(map(int, input().split())) for _ in range(H)], dtype=np.int64)
NONE = -(1 << 60)
steps = min(K, H * W)
dp = np.full((H + 2, W + 2), NONE, dtype=np.int64)  # まわりを 1 マス広げておく
dp[si, sj] = 0
for _ in range(steps):
    best = dp[1:-1, 1:-1].copy()
    for near in (dp[:-2, 1:-1], dp[2:, 1:-1], dp[1:-1, :-2], dp[1:-1, 2:]):
        np.maximum(best, near, out=best)
    dp[1:-1, 1:-1] = best + A
result = dp[1:-1, 1:-1]
result = np.where(result >= 0, result + (K - steps) * A, 0)
print(result.max())
