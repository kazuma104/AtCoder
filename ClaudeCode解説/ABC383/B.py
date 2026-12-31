from itertools import combinations

H, W, D = map(int, input().split())
S = [input() for _ in range(H)]
F = [(i, j) for i in range(H) for j in range(W) if S[i][j] == "."]
best = 0
for (a, b), (c, d) in combinations(F, 2):
    n = sum(abs(x - a) + abs(y - b) <= D or abs(x - c) + abs(y - d) <= D for x, y in F)
    best = max(best, n)
print(best)
