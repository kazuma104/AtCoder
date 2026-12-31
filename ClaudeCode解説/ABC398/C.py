from collections import Counter

N = int(input())
A = list(map(int, input().split()))
count = Counter(A)
best = max([a for a in count if count[a] == 1], default=-1)
print(A.index(best) + 1 if best > 0 else -1)
