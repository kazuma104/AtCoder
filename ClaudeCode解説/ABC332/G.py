import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M = data[:2].tolist()
A = data[2:2 + N].tolist()
B = data[2 + N:]
top = N * (N + 1) // 2
best = np.full(top + 1, -10**18, dtype=np.int64)
best[0] = 0
for i, a in enumerate(A, 1):
    best[i:] = np.maximum(best[i:], best[:-i] + a)
j = np.arange(1, M + 1)
# s <= limit なら j * s、それより大きければ B_j
limit = np.minimum(B // j, top + 1)
order = np.argsort(limit, kind="stable")
limit = limit[order]
sum_B = np.concatenate([[0], np.cumsum(B[order])])
sum_j = np.concatenate([[0], np.cumsum(j[order])])
s = np.arange(top + 1)
k = np.searchsorted(limit, s, side="left")  # limit < s の個数
f = sum_B[k] + (sum_j[M] - sum_j[k]) * s
print(int((sum(A) - best + f).min()))
