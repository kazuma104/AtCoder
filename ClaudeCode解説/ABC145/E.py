import sys
import numpy as np
input = sys.stdin.readline

N, T = map(int, input().split())
dishes = sorted(tuple(map(int, input().split())) for _ in range(N))

dp = np.zeros(T, dtype=np.int64)  # dp[0] 〜 dp[T-1]
best = 0
for a, b in dishes:
    best = max(best, int(dp[-1]) + b)  # この料理を最後に食べる
    if a < T:
        dp[a:] = np.maximum(dp[a:], dp[:-a] + b)
print(best)
