import sys

data = list(map(int, sys.stdin.buffer.read().split()))
for a, b, c in zip(data[1::3], data[2::3], data[3::3]):
    print(min(a, c, (a + b + c) // 3))
