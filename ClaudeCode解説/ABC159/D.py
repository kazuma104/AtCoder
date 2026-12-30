from collections import Counter

N = int(input())
A = list(map(int, input().split()))
count = Counter(A)
total = sum(c * (c - 1) // 2 for c in count.values())
for a in A:
    print(total - (count[a] - 1))
