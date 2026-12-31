import numpy as np

N = int(input())
L = list(map(int, input().split()))
place = np.array([1], dtype=np.int64)
count = np.array([0])
for x in L:
    new = np.concatenate([place + 2 * x, place - 2 * x])
    old = np.concatenate([place, place])
    count = np.concatenate([count, count]) + ((new > 0) != (old > 0))
    place = new
print(int(count.max()))
