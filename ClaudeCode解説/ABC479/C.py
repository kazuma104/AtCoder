import numpy as np

N, W = map(int, input().split())
taste = np.zeros(1, dtype=np.int64)
size = np.zeros(1, dtype=np.int64)
for _ in range(N):
    a, b = map(int, input().split())
    taste = np.concatenate((taste, taste + a))
    size = np.concatenate((size, size + b))
print(taste[size <= W].max())
