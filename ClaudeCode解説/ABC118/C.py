from math import gcd

N = int(input())
g = 0
for a in map(int, input().split()):
    g = gcd(g, a)
print(g)
