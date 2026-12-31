from itertools import permutations

M = int(input())
S = [input() for _ in range(3)]
best = 10**9
for digit in "0123456789":
    if not all(digit in s for s in S):
        continue
    for order in permutations(S):
        t = -1
        for s in order:
            t += 1
            while s[t % M] != digit:
                t += 1
        best = min(best, t)
print(best if best < 10**9 else -1)
