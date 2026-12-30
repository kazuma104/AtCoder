import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, Q = int(data[0]), int(data[1])
rng = np.random.default_rng()
code = rng.integers(0, 2**63, N + 1, dtype=np.uint64)
A = np.zeros(N + 1, dtype=np.uint64)
B = np.zeros(N + 1, dtype=np.uint64)
A[1:] = np.cumsum(code[data[2:2 + N]])
B[1:] = np.cumsum(code[data[2 + N:2 + 2 * N]])
l, r, L, R = data[2 + 2 * N:].reshape(-1, 4).T
same = (A[r] - A[l - 1]) == (B[R] - B[L - 1])
print("\n".join("Yes" if x else "No" for x in same.tolist()))
