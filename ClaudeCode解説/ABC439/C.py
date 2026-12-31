import numpy as np

N = int(input())
square = np.arange(3200, dtype=np.int64) ** 2
count = np.zeros(N + 1, dtype=np.int8)
for x in range(1, 3200):
    n = x * x + square[x + 1:]
    n = n[n <= N]
    if len(n) == 0:
        break
    count[n] += 1
ans = np.flatnonzero(count == 1).tolist()
print(len(ans))
print(*ans)
