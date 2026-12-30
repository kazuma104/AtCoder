from itertools import combinations
from math import sqrt

N = int(input())
points = [tuple(map(int, input().split())) for _ in range(N)]

centers = []
for (x1, y1), (x2, y2) in combinations(points, 2):
    centers.append(((x1 + x2) / 2, (y1 + y2) / 2))

for (ax, ay), (bx, by), (cx, cy) in combinations(points, 3):
    # a を原点に動かして計算する
    bx, by, cx, cy = bx - ax, by - ay, cx - ax, cy - ay
    d = 2 * (bx * cy - by * cx)
    if d == 0:  # 一直線
        continue
    b2 = bx * bx + by * by
    c2 = cx * cx + cy * cy
    centers.append((ax + (cy * b2 - by * c2) / d, ay + (bx * c2 - cx * b2) / d))

best = min(max((px - x)**2 + (py - y)**2 for px, py in points) for x, y in centers)
print(sqrt(best))
