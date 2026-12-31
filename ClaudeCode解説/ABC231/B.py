from collections import Counter

N = int(input())
c = Counter(input() for _ in range(N))
print(c.most_common(1)[0][0])
