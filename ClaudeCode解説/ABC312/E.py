import sys
import numpy as np

data = list(map(int, sys.stdin.buffer.read().split()))
N = data[0]
G = np.zeros((100, 100, 100), dtype=np.int64)
for i in range(N):
    a, b, c, d, e, f = data[1 + 6 * i:7 + 6 * i]
    G[a:d, b:e, c:f] = i + 1
pairs = []
for p, q in ((G[1:], G[:-1]), (G[:, 1:], G[:, :-1]), (G[:, :, 1:], G[:, :, :-1])):
    p, q = p.ravel(), q.ravel()
    ok = (p != q) & (p > 0) & (q > 0)
    p, q = p[ok], q[ok]
    pairs.append(np.minimum(p, q) * (N + 1) + np.maximum(p, q))
pairs = np.unique(np.concatenate(pairs))
count = np.bincount(pairs // (N + 1), minlength=N + 1)
count += np.bincount(pairs % (N + 1), minlength=N + 1)
print("\n".join(map(str, count[1:].tolist())))
