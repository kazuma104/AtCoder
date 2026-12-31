import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
C, D = data[1::2], data[2::2]


def root(x):  # 平方根の切り捨て
    r = np.sqrt(x.astype(np.float64)).astype(np.int64)
    r -= r * r > x
    r += (r + 1) * (r + 1) <= x
    return r


ans = np.zeros(len(C), dtype=np.int64)
for d in range(1, 11):
    l = np.maximum(C + 1, 10 ** (d - 1))
    r = np.minimum(C + D, 10**d - 1)
    ok = np.flatnonzero(l <= r)
    base = C[ok] * 10**d
    ans[ok] += root(base + r[ok]) - root(base + l[ok] - 1)
print("\n".join(map(str, ans.tolist())))
