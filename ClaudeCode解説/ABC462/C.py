import sys

data = list(map(int, sys.stdin.buffer.read().split()))
points = sorted(zip(data[1::2], data[2::2]))
low = 10**9
ans = 0
for x, y in points:
    if y < low:
        ans += 1
        low = y
print(ans)
