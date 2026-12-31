import sys
from math import hypot

input = sys.stdin.readline
N = int(input())
x = y = 0
ans = 0
for _ in range(N):
    a, b = map(int, input().split())
    ans += hypot(a - x, b - y)
    x, y = a, b
print(ans + hypot(x, y))
