import numpy as np

H, W, N, h, w = map(int, input().split())
A = np.array([list(map(int, input().split())) for _ in range(H)])
hidden = np.zeros((H - h + 1, W - w + 1), dtype=int)
kinds = 0
for v in range(1, N + 1):
    rows, cols = np.nonzero(A == v)
    if len(rows) == 0:
        continue
    kinds += 1
    top = max(0, rows.max() - h + 1)
    left = max(0, cols.max() - w + 1)
    hidden[top:rows.min() + 1, left:cols.min() + 1] += 1
for row in kinds - hidden:
    print(*row)
