import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M = int(data[0]), int(data[1])
A, B = data[2:2 + N], data[2 + N:]
sign = np.ones(N, dtype=np.int64)
sign[1::2] = -1
# x = 0 のときの目標 c：c_1 = A_1、c_{i+1} = B_i - c_i
goal = sign * np.cumsum(sign * np.concatenate((A[:1], B)))
e = (goal - A) % M
plus, minus = np.sort(e[::2]), np.sort(e[1::2])
X = np.concatenate(([0], M - plus, minus + 1))
X = X[X < M]
cost = int(e.sum()) + X * (len(plus) - len(minus))
cost -= M * (len(plus) - np.searchsorted(plus, M - X, "left"))  # e >= M - x
cost += M * np.searchsorted(minus, X, "left")  # e < x
print(int(cost.min()))
