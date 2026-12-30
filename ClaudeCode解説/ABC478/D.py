import sys
from itertools import accumulate

data = list(map(int, sys.stdin.buffer.read().split()))
N, Q = data[0], data[1]
change = [0] * (N + 2)
now, end = 0, 0
for x, l, r in sorted(zip(data[4::3], data[2::3], data[3::3])):
    if x != now:
        now, end = x, 0
    l = max(l, end + 1)
    if l <= r:
        change[l] += 1
        change[r + 1] -= 1
        end = r
print(*list(accumulate(change))[1:N + 1])
