from itertools import combinations

N = int(input())
d = map(int, input().split())
print(sum(a * b for a, b in combinations(d, 2)))
