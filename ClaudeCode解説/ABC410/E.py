import numpy as np

N, H, M = map(int, input().split())
dp = np.full(H + 1, -1, dtype=np.int64)
dp[H] = M
ans = N
for i in range(N):
    a, b = map(int, input().split())
    new = dp - b
    if a <= H:
        new[:H + 1 - a] = np.maximum(new[:H + 1 - a], dp[a:])
    new[new < 0] = -1
    dp = new
    if dp.max() < 0:
        ans = i
        break
print(ans)
