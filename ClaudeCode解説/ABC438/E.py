import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, Q = int(data[0]), int(data[1])
to = data[2:2 + N] - 1
total = np.arange(1, N + 1)
T = data[2 + N::2].copy()
now = data[3 + N::2] - 1
water = np.zeros(Q, dtype=np.int64)
while T.any():
    go = np.flatnonzero(T & 1)
    water[go] += total[now[go]]
    now[go] = to[now[go]]
    total = total + total[to]
    to = to[to]
    T >>= 1
print("\n".join(map(str, water.tolist())))
