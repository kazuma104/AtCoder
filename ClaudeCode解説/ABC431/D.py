import sys
import numpy as np

data = list(map(int, sys.stdin.read().split()))
N = data[0]
W, H, B = data[1::3], data[2::3], data[3::3]
half = sum(W) // 2
dp = np.zeros(half + 1, dtype=np.int64)  # dp[w] = 頭の重さが w 以下のときの、増える分の最大
for w, h, b in zip(W, H, B):
    if h > b and w <= half:
        dp[w:] = np.maximum(dp[w:], dp[:half + 1 - w] + (h - b))
print(sum(B) + int(dp[half]))
