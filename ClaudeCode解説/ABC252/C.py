N = int(input())
S = [input() for _ in range(N)]
best = 10**9
for d in "0123456789":
    count = [0] * 10
    for s in S:
        count[s.index(d)] += 1
    finish = max(p + 10 * (count[p] - 1) for p in range(10) if count[p] > 0)
    best = min(best, finish)
print(best)
