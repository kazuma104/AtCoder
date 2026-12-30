import sys
import numpy as np
input = sys.stdin.readline

H, N = map(int, input().split())
spells = np.array([input().split() for _ in range(N)], dtype=np.int64)
A = spells[:, 0]
B = spells[:, 1]

dp = np.zeros(H + 1, dtype=np.int64)
for h in range(1, H + 1):
    dp[h] = (dp[np.maximum(h - A, 0)] + B).min()
print(int(dp[H]))
