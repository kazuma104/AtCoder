import sys
from bisect import bisect_right
from itertools import accumulate

data = list(map(int, sys.stdin.buffer.read().split()))
N, Q = data[0], data[1]
P = [0] + list(accumulate(data[2:2 + N]))
PP = list(accumulate(P))
ends = [i * (i + 1) // 2 for i in range(N + 1)]


def F(x):
    i = bisect_right(ends, x) - 1
    return PP[i] + P[x - ends[i]]


for l, r in zip(data[2 + N::2], data[3 + N::2]):
    print(F(r) - F(l - 1))
