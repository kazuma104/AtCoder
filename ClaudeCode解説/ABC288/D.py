import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, K = int(data[0]), int(data[1])
A = data[2:2 + N]
queries = data[3 + N:].reshape(-1, 2)
l, r = queries[:, 0] - 1, queries[:, 1]
ok = np.ones(len(l), dtype=bool)
index = np.arange(N)
for k in range(K):
    part = np.where(index % K == k, A, 0)
    total = np.concatenate([[0], np.cumsum(part)])
    s = total[r] - total[l]
    if k == 0:
        base = s
    else:
        ok &= s == base
print("\n".join(np.where(ok, "Yes", "No").tolist()))
