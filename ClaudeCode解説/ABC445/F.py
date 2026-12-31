import sys
import numpy as np

data = np.array(sys.stdin.read().split(), dtype=np.int64)
N, K = int(data[0]), int(data[1])
C = data[2:].reshape(N, N)


def times(X, Y):
    return (X[:, :, None] + Y[None, :, :]).min(axis=1)


ans = None
while K > 0:
    if K & 1:
        ans = C if ans is None else times(ans, C)
    C = times(C, C)
    K >>= 1
print("\n".join(map(str, np.diag(ans).tolist())))
