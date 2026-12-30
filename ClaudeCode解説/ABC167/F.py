import sys

N, *S = sys.stdin.read().split()

up, down = [], []
for s in S:
    height = low = 0
    for c in s:
        height += 1 if c == "(" else -1
        low = min(low, height)
    if height >= 0:
        up.append((low, height))
    else:
        down.append((low, height))

up.sort(key=lambda p: -p[0])
down.sort(key=lambda p: -(p[1] - p[0]))

height = 0
ok = True
for low, end in up + down:
    if height + low < 0:
        ok = False
        break
    height += end
print("Yes" if ok and height == 0 else "No")
