N, K = map(int, input().split())
C = input().split()
count = {}
best = 0
for i, c in enumerate(C):
    count[c] = count.get(c, 0) + 1
    if i >= K:  # 左から1個出す
        old = C[i - K]
        count[old] -= 1
        if count[old] == 0:
            del count[old]
    best = max(best, len(count))
print(best)
