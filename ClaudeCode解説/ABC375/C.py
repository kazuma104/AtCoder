import sys
import numpy as np

lines = sys.stdin.read().split()
N = int(lines[0])
A = np.array([list(s.encode()) for s in lines[1:]], dtype=np.uint8)
i = np.arange(N)
side = np.minimum(i, N - 1 - i) + 1
ring = np.minimum(side[:, None], side[None, :]) % 4  # 何回まわるか
B = A.copy()
for k in range(1, 4):
    B = np.where(ring == k, np.rot90(A, -k), B)
print("\n".join(row.tobytes().decode() for row in B))
