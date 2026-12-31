from itertools import permutations

N = int(input())
S = [input() for _ in range(N)]
print("Yes" if any((a + b) == (a + b)[::-1] for a, b in permutations(S, 2)) else "No")
