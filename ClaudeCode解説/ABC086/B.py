from math import isqrt

a, b = input().split()
n = int(a + b)
print("Yes" if isqrt(n) ** 2 == n else "No")
