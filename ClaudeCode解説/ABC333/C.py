from itertools import combinations_with_replacement

N = int(input())
repunits = [int("1" * k) for k in range(1, 13)]
sums = {sum(c) for c in combinations_with_replacement(repunits, 3)}
print(sorted(sums)[N - 1])
