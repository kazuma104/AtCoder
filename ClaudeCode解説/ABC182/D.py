N = int(input())
A = list(map(int, input().split()))
position = prefix = highest = 0
best = 0
for a in A:
    prefix += a
    highest = max(highest, prefix)
    best = max(best, position + highest)
    position += prefix
print(best)
