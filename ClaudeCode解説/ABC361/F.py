from math import isqrt

N = int(input())
others = set()  # 2 乗でない、a の 3 乗以上の数
a = 2
while a**3 <= N:
    x = a**3
    while x <= N:
        if isqrt(x) ** 2 != x:
            others.add(x)
        x *= a
    a += 1
print(isqrt(N) + len(others))
