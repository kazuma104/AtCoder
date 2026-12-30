N = int(input())
best = {}
for a in map(int, input().split()):
    best[a] = best.get(a - 1, 0) + 1
print(max(best.values()))
