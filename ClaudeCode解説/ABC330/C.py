from math import isqrt

D = int(input())
best = D
for x in range(isqrt(D) + 1):
    rest = D - x * x
    y = isqrt(rest)
    a = rest - y * y  # y
    b = (y + 1) * (y + 1) - rest  # y + 1
    if a < best:
        best = a
    if b < best:
        best = b
print(best)
