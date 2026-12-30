import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
C = data[1:].reshape(2**N, N)
f = np.zeros((2**N, N + 1), dtype=np.int64)
f[:, 1:] = C
for h in range(1, N + 1):
    left, right = f[::2], f[1::2]
    f = np.maximum(left + right[:, h - 1:h], left[:, h - 1:h] + right)
print(int(f[0, N]))
