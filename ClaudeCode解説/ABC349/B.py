from collections import Counter

c = Counter(Counter(input()).values())
print("Yes" if all(v == 2 for v in c.values()) else "No")
