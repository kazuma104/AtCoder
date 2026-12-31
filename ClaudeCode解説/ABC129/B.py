N = int(input())
W = list(map(int, input().split()))
total = sum(W)
best = total
s = 0
for w in W[:-1]:
    s += w
    best = min(best, abs(total - 2 * s))
print(best)
