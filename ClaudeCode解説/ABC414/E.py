from math import isqrt

N = int(input())
s = isqrt(N)
total = 2 * sum(N // b for b in range(1, s + 1)) - s * s
print((N * (N + 1) // 2 - total) % 998244353)
