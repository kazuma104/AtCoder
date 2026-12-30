from itertools import combinations

N, M = map(int, input().split())
for numbers in combinations(range(1, M + 1), N):
    print(*numbers)
