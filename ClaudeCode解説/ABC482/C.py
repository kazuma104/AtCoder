import sys
from bisect import bisect_left, bisect_right

data = list(map(int, sys.stdin.buffer.read().split()))
N, Q = data[2], data[3]
p = 4 + 2 * N
rows = sorted(data[4:p:2])
columns = sorted(data[5:p:2])
out = []
for i in range(p, p + 3 * Q, 3):
    line = rows if data[i] == 1 else columns
    out.append(bisect_right(line, data[i + 2]) - bisect_left(line, data[i + 1]))
print("\n".join(map(str, out)))
