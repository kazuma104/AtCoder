from itertools import groupby

N = int(input())
S = input()
W = list(map(int, input().split()))
now = S.count("1")
best = now
people = sorted(zip(W, S))
for _, group in groupby(people, key=lambda p: p[0]):
    for _, s in group:
        now += 1 if s == "0" else -1
    best = max(best, now)
print(best)
