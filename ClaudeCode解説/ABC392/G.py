import numpy as np

N = int(input())
S = np.array(input().split(), dtype=np.int64)
L = 10**6 + 1
f = np.zeros(L)
f[S] = 1
size = 1 << 21  # 2 * 10^6 より大きい
F = np.fft.rfft(f, size)
g = np.rint(np.fft.irfft(F * F, size)).astype(np.int64)
print(int(((g[2 * S] - 1) // 2).sum()))
