from math import isqrt

BASE = 10000
X, Y, R = (round(float(s) * BASE) for s in input().split())

count = 0
# 範囲の中の x（整数）を順に見る。切り上げは -(-a // b)
for x in range(-(-(X - R) // BASE), (X + R) // BASE + 1):
    half = isqrt(R * R - (x * BASE - X)**2)
    top = (Y + half) // BASE
    bottom = -(-(Y - half) // BASE)
    count += top - bottom + 1
print(count)
