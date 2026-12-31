P = [tuple(map(int, input().split())) for _ in range(4)]
ok = True
for i in range(4):
    ax, ay = P[i]
    bx, by = P[(i + 1) % 4]
    cx, cy = P[(i + 2) % 4]
    if (bx - ax) * (cy - by) - (by - ay) * (cx - bx) <= 0:
        ok = False
print("Yes" if ok else "No")
