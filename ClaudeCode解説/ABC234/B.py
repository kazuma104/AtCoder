from itertools import combinations

N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
best = max((a - c) ** 2 + (b - d) ** 2 for (a, b), (c, d) in combinations(P, 2))
print(best ** 0.5)
