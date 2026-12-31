from math import isqrt
import numpy as np

X = int(input())
D = 4 * X - 1
divisors = []
d = np.arange(1, isqrt(abs(D)) + 1, 2, dtype=np.int64)
if len(d) == 0:
    d = np.array([1], dtype=np.int64)
divisors = d[abs(D) % d == 0].tolist()
ans = set()
for d in divisors:
    for d in (d, -d):
        e = D // d
        for a, b in ((d, e), (e, d)):
            ans.add(((b - a) // 2 - 1) // 2)
ans = sorted(ans)
print(len(ans))
print(*ans)
