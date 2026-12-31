from collections import Counter

c = sorted(Counter(input().split()).values(), reverse=True)
print("Yes" if len(c) >= 2 and c[0] >= 3 and c[1] >= 2 else "No")
