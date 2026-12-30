import sys
from itertools import accumulate

data = list(map(int, sys.stdin.buffer.read().split()))
N, D = data[0], data[1]
change = [0] * (10**6 + 2)
for s, t in zip(data[2::2], data[3::2]):
    if s <= t - D:
        change[s] += 1
        change[t - D + 1] -= 1
print(sum(c * (c - 1) // 2 for c in accumulate(change)))
