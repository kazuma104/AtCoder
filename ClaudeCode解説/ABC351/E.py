import sys

data = list(map(int, sys.stdin.buffer.read().split()))
X, Y = data[1::2], data[2::2]
groups = [[[], []], [[], []]]
for x, y in zip(X, Y):
    g = groups[(x + y) % 2]
    g[0].append(x + y)
    g[1].append(x - y)
total = 0
for g in groups:
    for values in g:
        values.sort()
        n = len(values)
        total += sum(a * (2 * i - n + 1) for i, a in enumerate(values))
print(total // 2)
