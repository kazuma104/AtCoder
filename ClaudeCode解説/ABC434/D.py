import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
U, D, L, R = data[1:].reshape(-1, 4).T
X = 2002
change = (
    np.bincount(U * X + L, minlength=X * X)
    + np.bincount((D + 1) * X + R + 1, minlength=X * X)
    - np.bincount((D + 1) * X + L, minlength=X * X)
    - np.bincount(U * X + R + 1, minlength=X * X)
).reshape(X, X)
cover = change.cumsum(axis=0).cumsum(axis=1)  # マスを覆う雲の数
zero = int((cover[1:2001, 1:2001] == 0).sum())
one = (cover == 1).astype(np.int64).cumsum(axis=0).cumsum(axis=1)
ans = zero + one[D, R] - one[U - 1, R] - one[D, L - 1] + one[U - 1, L - 1]
print("\n".join(map(str, ans.tolist())))
