import sys
from bisect import bisect_left, bisect_right

data = list(map(int, sys.stdin.buffer.read().split()))
N, Q = data[0], data[1]
p = 2 + 2 * N
L = sorted(data[2:p:2])
R = sorted(data[3:p:2])
out = []
for s, e in zip(data[p::2], data[p + 1::2]):
    out.append(bisect_right(R, s) + N - bisect_left(L, e))
print("\n".join(map(str, out)))
