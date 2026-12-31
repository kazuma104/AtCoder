from itertools import combinations_with_replacement

N, M, Q = map(int, input().split())
rules = [tuple(map(int, input().split())) for _ in range(Q)]
best = 0
for A in combinations_with_replacement(range(1, M + 1), N):
    score = sum(d for a, b, c, d in rules if A[b - 1] - A[a - 1] == c)
    best = max(best, score)
print(best)
