from collections import Counter

N = int(input())
votes = Counter(input() for _ in range(N))
print(votes.most_common(1)[0][0])
