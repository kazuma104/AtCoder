from math import atan2, degrees

a, b, x = map(int, input().split())
s = x / a  # 横から見た水の面積
if s >= a * b / 2:
    h = 2 * (a * b - s) / a
    print(degrees(atan2(h, a)))
else:
    w = 2 * s / b
    print(degrees(atan2(b, w)))
