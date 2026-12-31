import sys
from math import gcd
input = sys.stdin.readline

N, M = map(int, input().split())
operations = []
for _ in range(M):
    a, c = map(int, input().split())
    operations.append((c, a))
operations.sort()

ans = 0
g = N  # かたまりの数
for c, a in operations:
    new = gcd(g, a)
    ans += (g - new) * c
    g = new
print(ans if g == 1 else -1)
