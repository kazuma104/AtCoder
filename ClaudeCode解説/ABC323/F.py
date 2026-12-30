xa, ya, xb, yb, xc, yc = map(int, input().split())


def walk(x1, y1, x2, y2, bx, by):  # 荷物 (bx, by) をよけて行く距離
    d = abs(x1 - x2) + abs(y1 - y2)
    if x1 == x2 == bx and min(y1, y2) < by < max(y1, y2):
        d += 2
    if y1 == y2 == by and min(x1, x2) < bx < max(x1, x2):
        d += 2
    return d


dx, dy = xc - xb, yc - yb
best = 10**20
sx = xb - 1 if dx > 0 else xb + 1  # 横に押すときに立つ場所
sy = yb - 1 if dy > 0 else yb + 1  # 縦に押すときに立つ場所
turn = 2 if dx != 0 and dy != 0 else 0
if dx != 0:  # 横から
    best = min(best, walk(xa, ya, sx, yb, xb, yb))
if dy != 0:  # 縦から
    best = min(best, walk(xa, ya, xb, sy, xb, yb))
print(best + abs(dx) + abs(dy) + turn)
