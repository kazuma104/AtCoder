import math
import numpy as np

N = int(input())
S = input()
goal = sum(16 ** int(c) for c in S)
code = np.array([16**d for d in range(10)], dtype=np.int64)
x = np.arange(math.isqrt(10**N - 1) + 1, dtype=np.int64) ** 2
total = np.zeros(len(x), dtype=np.int64)
for _ in range(N):
    q = x // 10
    total += code[x - q * 10]
    x = q
print(int((total == goal).sum()))
