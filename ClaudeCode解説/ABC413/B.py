from itertools import permutations

N = int(input())
S = [input() for _ in range(N)]
print(len({a + b for a, b in permutations(S, 2)}))
