from math import gcd

N, X = map(int, input().split())
D = 0
for x in map(int, input().split()):
    D = gcd(D, abs(x - X))
print(D)
