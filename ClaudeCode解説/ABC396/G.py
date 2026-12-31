import sys
import numpy as np

H, W, *rows = sys.stdin.read().split()
W = int(W)
size = 1 << W
count = np.bincount([int(r, 2) for r in rows], minlength=size).astype(np.int64)
ones = np.zeros(1, dtype=np.int64)  # ones[y] = y の 1 のビットの個数
for _ in range(W):
    ones = np.concatenate((ones, ones + 1))
cost = np.minimum(ones, W - ones)


def transform(a):
    for b in range(W):
        a = a.reshape(-1, 2, 1 << b)
        a = np.stack((a[:, 0] + a[:, 1], a[:, 0] - a[:, 1]), axis=1)
    return a.ravel()


f = transform(transform(count) * transform(cost)) // size
print(f.min())
