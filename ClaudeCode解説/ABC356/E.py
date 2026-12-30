import numpy as np

N = int(input())
A = np.array(input().split(), dtype=np.int64)
TOP = 10**6
count = np.bincount(A, minlength=TOP + 1)
more = np.cumsum(count[::-1])[::-1]  # x 以上の個数
ans = 0
for a in np.flatnonzero(count).tolist():
    c = int(count[a])
    ans += c * (int(more[a::a].sum()) - c) + c * (c - 1) // 2
print(ans)
