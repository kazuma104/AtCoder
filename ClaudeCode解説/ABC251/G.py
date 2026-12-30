import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
P = data[1:1 + 2 * N].reshape(-1, 2)
pos = 1 + 2 * N
M = int(data[pos])
U = data[pos + 1:pos + 1 + 2 * M].reshape(-1, 2)
pos += 1 + 2 * M
A = data[pos + 1:].reshape(-1, 2)

inside = np.ones(len(A), dtype=bool)
for i in range(N):
    p = P[i]
    dx, dy = P[(i + 1) % N] - p
    # 外積(d, x) = dx * x[1] - dy * x[0]
    need = dx * p[1] - dy * p[0] + (dx * U[:, 1] - dy * U[:, 0]).max()
    inside &= dx * A[:, 1] - dy * A[:, 0] >= need
print("\n".join("Yes" if x else "No" for x in inside.tolist()))
