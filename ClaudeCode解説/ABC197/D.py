from math import sin, cos, pi

N = int(input())
x0, y0 = map(int, input().split())
x1, y1 = map(int, input().split())
cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
dx, dy = x0 - cx, y0 - cy
t = 2 * pi / N
print(cx + dx * cos(t) - dy * sin(t), cy + dx * sin(t) + dy * cos(t))
