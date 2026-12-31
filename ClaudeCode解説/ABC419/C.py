import sys

data = list(map(int, sys.stdin.buffer.read().split()))
R, C = data[1::2], data[2::2]
print(max((max(R) - min(R) + 1) // 2, (max(C) - min(C) + 1) // 2))
