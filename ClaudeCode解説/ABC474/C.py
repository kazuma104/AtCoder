import sys

data = list(map(int, sys.stdin.buffer.read().split()))
N, Q = data[0], data[1]
P = data[2:2 + N]
moved = [False] * (N + 1)
tail = []
for a in reversed(data[2 + N:]):
    if not moved[a]:
        moved[a] = True
        tail.append(a)
print(*[p for p in P if not moved[p]], *reversed(tail))
