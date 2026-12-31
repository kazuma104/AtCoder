sx, sy = map(int, input().split())
tx, ty = map(int, input().split())
if (sx + sy) % 2 == 1:
    sx -= 1
if (tx + ty) % 2 == 1:
    tx -= 1
dx, dy = abs(sx - tx), abs(sy - ty)
print(dy + max(0, dx - dy) // 2)
