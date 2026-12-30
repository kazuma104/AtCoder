import sys
import numpy as np

H, W = map(int, input().split())
grid = np.array([list(sys.stdin.readline().strip().encode()) for _ in range(H)]) - ord("a")
row = np.zeros((H, 26), dtype=np.int64)  # 行ごとの色の個数
col = np.zeros((W, 26), dtype=np.int64)
for c in range(26):
    same = grid == c
    row[:, c] = same.sum(axis=1)
    col[:, c] = same.sum(axis=0)
row_alive = np.ones(H, dtype=bool)
col_alive = np.ones(W, dtype=bool)
h, w = H, W
while True:
    r = np.flatnonzero(row_alive & (row.max(axis=1) == w)) if w >= 2 else []
    c = np.flatnonzero(col_alive & (col.max(axis=1) == h)) if h >= 2 else []
    if len(r) == 0 and len(c) == 0:
        break
    row_colors = row[r].argmax(axis=1) if len(r) else []
    col_colors = col[c].argmax(axis=1) if len(c) else []
    for x in row_colors:
        col[:, x] -= 1
    for x in col_colors:
        row[:, x] -= 1
    row_alive[r] = False
    col_alive[c] = False
    h -= len(r)
    w -= len(c)
print(h * w)
