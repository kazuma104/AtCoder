from math import cos, sin, radians

a, b, d = map(int, input().split())
t = radians(d)
print(a * cos(t) - b * sin(t), a * sin(t) + b * cos(t))
