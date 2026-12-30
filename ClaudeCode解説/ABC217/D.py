import sys
from bisect import bisect, insort
input = sys.stdin.readline

L, Q = map(int, input().split())
cuts = [0, L]
for _ in range(Q):
    c, x = map(int, input().split())
    if c == 1:
        insort(cuts, x)
    else:
        i = bisect(cuts, x)
        print(cuts[i] - cuts[i - 1])
