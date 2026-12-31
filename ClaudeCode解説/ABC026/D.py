from math import sin, pi

A, B, C = map(int, input().split())


def f(t):
    return A * t + B * sin(C * t * pi)


low, high = 0, 200  # f(low) < 100 <= f(high)
for _ in range(100):
    mid = (low + high) / 2
    if f(mid) < 100:
        low = mid
    else:
        high = mid
print(high)
