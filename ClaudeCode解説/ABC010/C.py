from math import sqrt

xa, ya, xb, yb, T, V = map(int, input().split())
n = int(input())
houses = [tuple(map(int, input().split())) for _ in range(n)]


def distance(x1, y1, x2, y2):
    return sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)


limit = T * V
ok = any(distance(xa, ya, x, y) + distance(x, y, xb, yb) <= limit
         for x, y in houses)
print("YES" if ok else "NO")
