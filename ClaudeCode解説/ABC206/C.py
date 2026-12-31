from collections import Counter

N = int(input())
count = Counter(input().split())
same = sum(c * (c - 1) // 2 for c in count.values())
print(N * (N - 1) // 2 - same)
