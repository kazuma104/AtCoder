import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
X, Y = data[1::2], data[2::2]
i, j = np.triu_indices(len(X), 1)
dx, dy = X[i] - X[j], Y[i] - Y[j]
g = np.gcd(dx, dy)
g[(dx < 0) | ((dx == 0) & (dy < 0))] *= -1  # 向きの符号をそろえる
W = 10**8


def pairs(key):  # 同じ値の組の個数
    key.sort()
    edge = np.flatnonzero(np.concatenate(([True], key[1:] != key[:-1], [True])))
    c = np.diff(edge)
    return int((c * (c - 1) // 2).sum())


ans = pairs(dx // g * W + dy // g)
ans -= pairs((X[i] + X[j]) * W + Y[i] + Y[j])
print(ans)
