import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
R, C, K = data[:3].tolist()
items = data[3:].reshape(-1, 3)
value = np.zeros((R, C), dtype=np.int64)
value[items[:, 0] - 1, items[:, 1] - 1] = items[:, 2]

top = np.zeros(C, dtype=np.int64)
for v in value:
    f = np.maximum.accumulate(top)  # 0 個
    for _ in range(3):  # 拾う個数を1つずつ増やす
        before = top.copy()  # 列 c で拾う直前の最大
        before[1:] = np.maximum(before[1:], f[:-1])
        f = np.maximum(f, np.maximum.accumulate(before + v))
    top = f
print(int(top[-1]))
