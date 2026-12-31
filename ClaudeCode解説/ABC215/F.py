import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)[1:].reshape(-1, 2)
data = data[np.argsort(data[:, 0])]
x, y = data[:, 0], data[:, 1]
high = np.maximum.accumulate(y)  # 先頭からの y の最大
low = np.minimum.accumulate(y)

ok, ng = 0, 10**9 + 1
while ng - ok > 1:
    d = (ok + ng) // 2
    count = np.searchsorted(x, x - d, side="right")  # 相手になれる点の数
    has = count > 0
    last = count[has] - 1
    if ((high[last] - y[has] >= d) | (y[has] - low[last] >= d)).any():
        ok = d
    else:
        ng = d
print(ok)
