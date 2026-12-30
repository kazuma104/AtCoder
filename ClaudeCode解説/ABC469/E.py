import numpy as np

N, K = map(int, input().split())
S = np.frombuffer(input().encode(), dtype=np.uint8)
p = np.flatnonzero(S == ord("o")).astype(np.float64)
m = len(p)
number = np.arange(m, dtype=np.float64)
low, high = 0.0, 1.0
for _ in range(35):
    x = (low + high) / 2
    left = np.minimum.accumulate((number - x * p)[:m - K + 1])
    right = (number + 1 - x * (p + 1))[K - 1:]
    if (right - left).max() >= 0:
        low = x
    else:
        high = x
print(high)
