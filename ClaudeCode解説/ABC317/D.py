import numpy as np

N = int(input())
districts = [tuple(map(int, input().split())) for _ in range(N)]
total = sum(z for x, y, z in districts)
INF = 10**18
dp = np.full(total + 1, INF, dtype=np.int64)
dp[0] = 0
for x, y, z in districts:
    cost = max(0, (y - x + 1) // 2)
    dp[z:] = np.minimum(dp[z:], dp[:-z] + cost)
print(dp[total // 2 + 1:].min())
