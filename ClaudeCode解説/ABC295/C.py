from collections import Counter

N = int(input())
print(sum(c // 2 for c in Counter(input().split()).values()))
