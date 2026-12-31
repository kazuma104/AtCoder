import numpy as np
from math import isqrt

N = int(input())
count = 0
A = 1
while A**3 <= N:
    rest = N // A
    B = np.arange(A, isqrt(rest) + 1, dtype=np.int64)
    count += int((rest // B - B + 1).sum())
    A += 1
print(count)
