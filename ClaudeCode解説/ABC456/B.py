from itertools import permutations

A = [list(map(int, input().split())) for _ in range(3)]
c = sum(A[0].count(x) * A[1].count(y) * A[2].count(z) for x, y, z in permutations([4, 5, 6]))
print(c / 216)
