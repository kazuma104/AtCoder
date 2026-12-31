from collections import Counter

N = int(input())
dice = []
for _ in range(N):
    K, *A = map(int, input().split())
    dice.append({x: c / K for x, c in Counter(A).items()})
dice.sort(key=len)
best = 0
for j in range(N):
    q = dice[j]
    for i in range(j):  # i の方が、目の種類が少ない
        total = 0
        for x, p in dice[i].items():
            if x in q:
                total += p * q[x]
        best = max(best, total)
print(best)
