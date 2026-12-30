import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, K = int(data[0]), int(data[1])
A = data[2:].reshape(N, N)
limit = K * K // 2

ng, ok = -1, int(A.max())
while ok - ng > 1:
    x = (ok + ng) // 2
    total = np.zeros((N + 1, N + 1), dtype=np.int64)
    total[1:, 1:] = (A > x).cumsum(axis=0).cumsum(axis=1)
    count = total[K:, K:] - total[:-K, K:] - total[K:, :-K] + total[:-K, :-K]
    if count.min() <= limit:
        ok = x
    else:
        ng = x
print(ok)
