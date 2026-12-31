from math import isqrt

N = int(input())
r = isqrt(N)
print(2 * sum(N // i for i in range(1, r + 1)) - r * r)
