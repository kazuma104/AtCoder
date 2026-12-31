R, X, Y = map(int, input().split())
d2 = X * X + Y * Y
if d2 < R * R:
    print(2)
else:
    k = 1
    while (k * R)**2 < d2:
        k += 1
    print(k)
