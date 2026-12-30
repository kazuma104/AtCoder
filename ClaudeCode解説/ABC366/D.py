import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
A = data[1:1 + N**3].reshape(N, N, N)
P = np.zeros((N + 1, N + 1, N + 1), dtype=np.int64)
P[1:, 1:, 1:] = A.cumsum(axis=0).cumsum(axis=1).cumsum(axis=2)
lx, rx, ly, ry, lz, rz = data[2 + N**3:].reshape(-1, 6).T
ans = 0
for x, sx in ((rx, 1), (lx - 1, -1)):
    for y, sy in ((ry, 1), (ly - 1, -1)):
        for z, sz in ((rz, 1), (lz - 1, -1)):
            ans = ans + sx * sy * sz * P[x, y, z]
print("\n".join(map(str, ans.tolist())))
