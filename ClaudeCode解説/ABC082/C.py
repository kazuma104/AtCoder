from collections import Counter

N = int(input())
count = Counter(map(int, input().split()))

ans = 0
for x, c in count.items():
    ans += c - x if c >= x else c
print(ans)
