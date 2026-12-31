from collections import Counter

N = int(input())
count = Counter(int(a) % 200 for a in input().split())
print(sum(c * (c - 1) // 2 for c in count.values()))
