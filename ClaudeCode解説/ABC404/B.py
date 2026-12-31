N = int(input())
S = [input() for _ in range(N)]
T = [input() for _ in range(N)]
best = 10 ** 9
for r in range(4):
    diff = sum(a != b for x, y in zip(S, T) for a, b in zip(x, y))
    best = min(best, r + diff)
    S = list(zip(*S[::-1]))
print(best)
