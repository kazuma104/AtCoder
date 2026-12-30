import numpy as np

N, K = map(int, input().split())
X = np.array(input().split(), dtype=np.int64) - 1
A = np.array(input().split(), dtype=np.int64)
place = np.arange(N)
while K:
    if K & 1:
        place = X[place]
    X = X[X]
    K >>= 1
print(*A[place].tolist())
