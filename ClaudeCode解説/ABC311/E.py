import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
H, W = data[:2].tolist()
a, b = data[3::2], data[4::2]
hole = np.zeros((H + 1, W + 1), dtype=bool)
hole[a, b] = True
flat = hole.ravel()
# before1[i], before2[i] = i 行目の、1 つ前・2 つ前のななめの列の値
before1 = np.zeros(H + 1, dtype=np.int64)
before2 = np.zeros(H + 1, dtype=np.int64)
ans = 0
for s in range(2, H + W + 1):  # i + j = s
    low, high = max(1, s - W), min(H, s - 1)
    now = np.zeros(H + 1, dtype=np.int64)
    d = np.minimum(before1[low - 1:high], before1[low:high + 1])  # 上と左
    d = np.minimum(d, before2[low - 1:high]) + 1  # 左上
    first = low * (W + 1) + s - low
    holes = flat[first:first + W * (high - low) + 1:W]
    d[holes] = 0
    now[low:high + 1] = d
    ans += int(d.sum())
    before1, before2 = now, before1
print(ans)
