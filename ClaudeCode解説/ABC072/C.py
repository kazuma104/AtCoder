from collections import Counter

N = int(input())
count = Counter()
for a in map(int, input().split()):
    for x in (a - 1, a, a + 1):
        count[x] += 1
print(max(count.values()))
