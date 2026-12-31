import sys
from collections import Counter
import numpy as np

data = list(map(int, sys.stdin.buffer.read().split()))
N, M = data[0], data[1]
A, B = data[2::2], data[3::2]
INF = 10**9
dp = np.full(M + 1, INF, dtype=np.int64)
dp[sum(A)] = 0
for d, c in Counter(b - a for a, b in zip(A, B)).items():
    if d == 0:
        continue
    k = 1
    while c > 0:
        k = min(k, c)  # k 枚の束
        shift = d * k
        new = dp.copy()
        if shift > 0:
            new[shift:] = np.minimum(new[shift:], dp[:-shift] + k)
        else:
            new[:shift] = np.minimum(new[:shift], dp[-shift:] + k)
        dp = new
        c -= k
        k *= 2
dp[dp >= INF] = -1
print("\n".join(map(str, dp.tolist())))
