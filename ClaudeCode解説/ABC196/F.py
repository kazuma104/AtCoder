import numpy as np

S = np.array([int(c) for c in input()], dtype=np.int64)
T = np.array([int(c) for c in input()], dtype=np.int64)
n, m = len(S), len(T)

size = 1
while size < n + m:
    size *= 2
# T を逆順にして畳み込む
product = np.fft.irfft(np.fft.rfft(S, size) * np.fft.rfft(T[::-1], size), size)
both = np.rint(product[m - 1:n]).astype(np.int64)  # 両方とも 1 の数

prefix = np.concatenate([[0], np.cumsum(S)])
ones = prefix[m:] - prefix[:n - m + 1]  # S の区間の中の 1 の数
print(int((ones + T.sum() - 2 * both).min()))
