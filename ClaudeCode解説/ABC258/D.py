import sys
input = sys.stdin.readline

N, X = map(int, input().split())
best = 10**20
total = 0
smallest = 10**10
for i in range(1, min(N, X) + 1):
    a, b = map(int, input().split())
    total += a + b
    smallest = min(smallest, b)
    best = min(best, total + (X - i) * smallest)
print(best)
