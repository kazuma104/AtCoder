import numpy as np

M, A, B = map(int, input().split())
p, q = np.divmod(np.arange(M * M, dtype=np.int64), M)
bad = (p == 0) | (q == 0)
go = q * M + (A * q + B * p) % M
for _ in range(20):
    bad |= bad[go]
    go = go[go]
print(int((~bad).sum()))
