import numpy as np

N = int(input())
A = np.array(input().split(), dtype=np.int64)
size = 1
for _ in range(N):
    # (上の桁, 今の桁, 下の桁) の形にする
    A = A.reshape(-1, 3, size)
    a0, a1, a2 = A[:, 0].copy(), A[:, 1].copy(), A[:, 2].copy()
    A[:, 0] = a1 - a2
    A[:, 1] = a0 + a2 - a1
    A[:, 2] = a1 - a0
    size *= 3
print(*A.ravel().tolist())
