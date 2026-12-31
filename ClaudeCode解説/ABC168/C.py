from math import cos, sin, pi, hypot

A, B, H, M = map(int, input().split())
hour = 2 * pi * (60 * H + M) / 720
minute = 2 * pi * M / 60
x = A * cos(hour) - B * cos(minute)
y = A * sin(hour) - B * sin(minute)
print(hypot(x, y))
