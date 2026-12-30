import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M, K = data[:3].tolist()
A, B = data[3:3 + 2 * N].reshape(-1, 2).T
C, D = data[3 + 2 * N:].reshape(-1, 2).T


def count(p):  # 濃度が p 以上の組の個数
    x = np.sort(A - p * (A + B))
    y = np.sort(C - p * (C + D))
    return int((M - np.searchsorted(y, -x)).sum())


low, high = 0.0, 1.0
for _ in range(50):
    mid = (low + high) / 2
    if count(mid) >= K:
        low = mid
    else:
        high = mid
print(f"{low * 100:.15f}")
