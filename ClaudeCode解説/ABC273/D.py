import sys
from bisect import bisect_left
input = sys.stdin.readline

H, W, r, c = map(int, input().split())
rows, cols = {}, {}
for _ in range(int(input())):
    a, b = map(int, input().split())
    rows.setdefault(a, [0, W + 1]).append(b)
    cols.setdefault(b, [0, H + 1]).append(a)
for walls in rows.values():
    walls.sort()
for walls in cols.values():
    walls.sort()

for _ in range(int(input())):
    d, l = input().split()
    l = int(l)
    if d in "LR":
        walls = rows.get(r, (0, W + 1))
        i = bisect_left(walls, c)
        c = max(c - l, walls[i - 1] + 1) if d == "L" else min(c + l, walls[i] - 1)
    else:
        walls = cols.get(c, (0, H + 1))
        i = bisect_left(walls, r)
        r = max(r - l, walls[i - 1] + 1) if d == "U" else min(r + l, walls[i] - 1)
    print(r, c)
