import numpy as np

N = int(input())
P = np.array(input().split(), dtype=np.int64) - 1
for _ in range(18):
    P = P[P]
c = np.bincount(P)
print(int((c * (c - 1) // 2).sum()))
