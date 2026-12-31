import sys
from bisect import bisect_left

data = list(map(int, sys.stdin.buffer.read().split()))
people = sorted(zip(data[1::2], data[2::2]), key=lambda p: (p[0], -p[1]))
last = []
for a, b in people:
    i = bisect_left(last, b)
    if i == len(last):
        last.append(b)
    else:
        last[i] = b
print(len(last))
