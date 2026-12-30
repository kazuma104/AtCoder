from itertools import combinations

N = int(input())
count = {c: 0 for c in "MARCH"}
for _ in range(N):
    first = input()[0]
    if first in count:
        count[first] += 1

print(sum(count[a] * count[b] * count[c] for a, b, c in combinations("MARCH", 3)))
