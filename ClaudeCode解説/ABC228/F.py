import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
H, W, h1, w1, h2, w2 = data[:6].tolist()
A = data[6:].reshape(H, W)
h2 = min(h1, h2)
w2 = min(w1, w2)

total = np.zeros((H + 1, W + 1), dtype=np.int64)
total[1:, 1:] = A.cumsum(axis=0).cumsum(axis=1)


def sums(h, w):  # h×w の長方形の合計の表
    return total[h:, w:] - total[:-h, w:] - total[h:, :-w] + total[:-h, :-w]


def window_max(a, length):  # 縦に length 個の中の最大
    now = 1
    while now < length:
        step = min(now, length - now)
        a = np.maximum(a[:-step], a[step:])
        now += step
    return a


black = sums(h1, w1)
white = sums(h2, w2)
white = window_max(white, h1 - h2 + 1)
white = window_max(white.T, w1 - w2 + 1).T
print(int((black - white).max()))
