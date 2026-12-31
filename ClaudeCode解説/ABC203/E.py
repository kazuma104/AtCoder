import sys
input = sys.stdin.readline

N, M = map(int, input().split())
rows = {}
for _ in range(M):
    x, y = map(int, input().split())
    rows.setdefault(x, []).append(y)

can = {N}
for x in sorted(rows):
    add = []
    remove = []
    for y in rows[x]:
        if y - 1 in can or y + 1 in can:
            add.append(y)
        else:
            remove.append(y)
    can.difference_update(remove)
    can.update(add)
print(len(can))
