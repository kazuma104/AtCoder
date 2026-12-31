import sys
import numpy as np

data = np.array(sys.stdin.read().split(), dtype=np.int64)
N = int(data[0])
sx, sy, tx, ty = data[1:5]
x, y, r = data[5:].reshape(N, 3).T

start = (x - sx) ** 2 + (y - sy) ** 2 == r * r  # s が乗っている円
goal = (x - tx) ** 2 + (y - ty) ** 2 == r * r
seen = start.copy()
stack = np.nonzero(start)[0].tolist()
while stack:
    i = stack.pop()
    d = (x - x[i]) ** 2 + (y - y[i]) ** 2
    touch = (d <= (r + r[i]) ** 2) & (d >= (r - r[i]) ** 2)
    new = np.nonzero(touch & ~seen)[0]
    seen[new] = True
    stack += new.tolist()
print("Yes" if (seen & goal).any() else "No")
