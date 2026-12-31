import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=float)
A, B, C = data[1:].reshape(-1, 3).T


def cost(p):  # 重さの値段を p にしたときの p + q
    return p + max(0.0, float(((C - A * p) / B).max()))


low, high = 0.0, float((C / A).max())
for _ in range(100):
    a = (2 * low + high) / 3
    b = (low + 2 * high) / 3
    if cost(a) < cost(b):
        high = b
    else:
        low = a
print(cost(low))
