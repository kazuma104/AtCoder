import sys
import numpy as np

MOD = 998244353
N = int(sys.stdin.readline())
A = list(map(int, sys.stdin.readline().split()))
used = [False] * (N + 1)
for a in A:
    if a > 0:
        used[a] = True
values = np.array([v for v in range(1, N + 1) if not used[v]], dtype=np.int64)
m = len(values)

# 場所を左から進めながら、left[v] = 左にある決まった値で v より大きいものの個数、
# right[v] = 右にある決まった値で v より小さいものの個数
left = np.zeros(m, dtype=np.int64)
right = np.zeros(m, dtype=np.int64)
fixed = np.array([v for v in range(1, N + 1) if used[v]], dtype=np.int64)
if m:
    right = np.searchsorted(fixed, values).astype(np.int64)
total = squares = rows = weighted = 0
cols = np.zeros(m, dtype=np.int64)
v = np.arange(m, dtype=np.int64)
X = 0
seen = np.zeros(N + 2, dtype=np.int64)  # 決まった場所同士の転倒数用
i = 0
for a in A:
    if a > 0:
        X += int(seen[a + 1:].sum())
        seen[a] = 1
        k = int(np.searchsorted(values, a))
        left[:k] += 1  # a より小さい値
        right[k:] -= 1  # a より大きい値
    else:
        c = left + right
        s = int(c.sum())
        total += s
        rows += s * s
        squares += int((c * c).sum())
        cols += c
        weighted += int((c * (i * (m - 1 - v) + (m - 1 - i) * v)).sum())
        i += 1


def inv(x):
    return pow(x % MOD, MOD - 2, MOD)


pairs = total * total - rows - sum(x * x for x in cols.tolist()) + squares
ES = total * inv(m)
ES2 = squares * inv(m) + pairs * inv(m * (m - 1))
EY = m * (m - 1) * inv(4)
EY2 = EY * EY + m * (m - 1) * (2 * m + 5) * inv(72)
ESY = (weighted * inv(m - 1) + total * (m - 1) * (m - 2) * inv(4)) * inv(m)
ans = X * X + ES2 + EY2 + 2 * X * ES + 2 * X * EY + 2 * ESY
for k in range(1, m + 1):
    ans = ans * k % MOD
print(ans % MOD)
