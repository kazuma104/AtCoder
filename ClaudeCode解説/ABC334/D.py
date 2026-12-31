import sys
from bisect import bisect_right
from itertools import accumulate

data = list(map(int, sys.stdin.buffer.read().split()))
N, Q = data[0], data[1]
total = list(accumulate(sorted(data[2:2 + N])))
print("\n".join(str(bisect_right(total, x)) for x in data[2 + N:]))
