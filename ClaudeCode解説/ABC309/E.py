import sys

data = list(map(int, sys.stdin.buffer.read().split()))
N, M = data[0], data[1]
P = [0, 0] + data[2:N + 1]
rest = [-1] * (N + 1)
for i in range(N + 1, N + 1 + 2 * M, 2):
    x, y = data[i], data[i + 1]
    rest[x] = max(rest[x], y)
for i in range(2, N + 1):
    rest[i] = max(rest[i], rest[P[i]] - 1)
print(sum(r >= 0 for r in rest[1:]))
