import numpy as np

N = int(input())
A = np.array(input().split(), dtype=np.int64)
B = np.array(input().split(), dtype=np.int64)
size = 1
while size < 2 * N:
    size *= 2
total = np.zeros(size // 2 + 1, dtype=complex)
for b in range(5):
    x = np.fft.rfft((A >> b & 1).astype(float), size)
    y = np.fft.rfft((B[::-1] >> b & 1).astype(float), size)  # 逆順にして掛ける
    total += (1 << b) * (x * y)
c = np.rint(np.fft.irfft(total, size)).astype(np.int64)[:2 * N]
common = c[:N] + c[N:]  # 輪なので、はみ出した分を足す
print(int(A.sum() + B.sum() - common.min()))
