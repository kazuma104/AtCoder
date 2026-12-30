import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, D = int(data[0]), int(data[1])
TOP = 2 * 10**6


def distances(X):  # D 以下の、距離の合計の値
    count = np.bincount(X + TOP, minlength=2 * TOP + 1)
    left = np.cumsum(count)  # x 以下の点の個数
    f = np.empty(2 * TOP + 1, dtype=np.int64)
    f[0] = (X + TOP).sum()
    f[1:] = f[0] + np.cumsum(2 * left[:-1] - N)
    return np.sort(f[f <= D])


f = distances(data[2::2])
g = distances(data[3::2])
print(int(np.searchsorted(g, D - f, side="right").sum()))
