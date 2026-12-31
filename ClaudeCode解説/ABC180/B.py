from math import sqrt

N = int(input())
x = [abs(int(v)) for v in input().split()]
print(sum(x))
print(sqrt(sum(v * v for v in x)))
print(max(x))
