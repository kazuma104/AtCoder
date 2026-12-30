import sys

data = list(map(int, sys.stdin.buffer.read().split()))
N = data[0]
free = [N - 1] * (N + 1)
for a in data[2:]:
    free[a] -= 1
print(*[k * (k - 1) * (k - 2) // 6 for k in free[1:]])
