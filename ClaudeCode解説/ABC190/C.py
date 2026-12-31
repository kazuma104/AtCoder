from itertools import product

N, M = map(int, input().split())
conditions = [tuple(map(int, input().split())) for _ in range(M)]
K = int(input())
people = [tuple(map(int, input().split())) for _ in range(K)]

best = 0
for choice in product(*people):
    dishes = set(choice)
    count = sum(1 for a, b in conditions if a in dishes and b in dishes)
    best = max(best, count)
print(best)
