import numpy as np

N = int(input())
A = np.array(input().split(), dtype=np.int64) - 1
for _ in range(18):
    A = A[A]
print(len(np.unique(A)))
