from itertools import combinations

numbers = list(map(int, input().split()))
sums = {sum(three) for three in combinations(numbers, 3)}
print(sorted(sums, reverse=True)[2])
