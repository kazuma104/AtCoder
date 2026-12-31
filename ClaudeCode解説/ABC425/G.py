import numpy as np

N, M = map(int, input().split())
A = np.unique(np.array(input().split(), dtype=np.int64))
B = 30
prefix = [A]
g = [np.zeros(len(A), dtype=np.int64)]
for b in range(1, B + 1):
    p, value = prefix[-1], g[-1]
    first = np.flatnonzero(np.concatenate(([True], p[1:] >> 1 != p[:-1] >> 1)))
    size = np.diff(np.concatenate((first, [len(p)])))
    total = np.add.reduceat(value, first)
    half = 1 << (b - 1)
    prefix.append(p[first] >> 1)
    g.append(np.where(size == 2, total, 2 * total + half * half))
ans = 0
for b in range(B):
    if M >> b & 1:
        x = (M >> b) ^ 1  # 上の桁（この桁を 0 にしたもの）
        # 上の桁について、一番近い p を探す
        p = 0
        for c in range(B - 1, b - 1, -1):
            want = 2 * p + (x >> (c - b) & 1)
            k = int(np.searchsorted(prefix[c], want))
            if k < len(prefix[c]) and prefix[c][k] == want:
                p = want
            else:
                p = want ^ 1
        k = int(np.searchsorted(prefix[b], p))
        ans += (x ^ p) * (1 << b) * (1 << b) + int(g[b][k])
print(ans)
