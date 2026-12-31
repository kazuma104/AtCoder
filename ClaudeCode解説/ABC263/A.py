from collections import Counter

c = Counter(input().split())
print("Yes" if sorted(c.values()) == [2, 3] else "No")
