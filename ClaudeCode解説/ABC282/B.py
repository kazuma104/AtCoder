from itertools import combinations

N, M = map(int, input().split())
S = [input() for _ in range(N)]
print(sum(all("o" in p for p in zip(a, b)) for a, b in combinations(S, 2)))
