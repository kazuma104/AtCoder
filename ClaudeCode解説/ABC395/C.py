N = int(input())
last = {}
best = N + 1
for i, a in enumerate(map(int, input().split())):
    if a in last:
        best = min(best, i - last[a] + 1)
    last[a] = i
print(best if best <= N else -1)
