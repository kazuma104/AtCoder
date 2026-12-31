import sys
import numpy as np
from math import pi

data = np.array(sys.stdin.read().split(), dtype=np.int64)
N = int(data[0])
x = data[1::2].astype(np.float64)
y = data[2::2].astype(np.float64)

EPS = 1e-11  # 角度の計算誤差の分の余裕
right = 0
obtuse = 0
for i in range(N):
    angle = np.arctan2(np.delete(y, i) - y[i], np.delete(x, i) - x[i])
    angle.sort()
    twice = np.concatenate([angle, angle + 2 * pi])
    a = np.searchsorted(twice, angle + pi / 2 - EPS)
    b = np.searchsorted(twice, angle + pi / 2 + EPS)
    c = np.searchsorted(twice, angle + pi)
    right += int((b - a).sum())  # ちょうど 90°
    obtuse += int((c - b).sum())  # 90° より大きく 180° より小さい

total = N * (N - 1) * (N - 2) // 6
print(total - right - obtuse, right, obtuse)
