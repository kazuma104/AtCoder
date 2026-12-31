import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, K = int(data[0]), int(data[1])
A = data[2:]
step = np.arange(1, N + 1)
low, high = int(A.min()), int(A[0]) + K + 1
while high - low > 1:
    x = (low + high) // 2
    times = (np.maximum(x - A, 0) + step - 1) // step
    if times.sum(dtype=np.float64) < 4e18 and int(times.sum()) <= K:
        low = x
    else:
        high = x
print(low)
