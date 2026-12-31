N, K = map(int, input().split())
A = list(map(int, input().split()))
P = [tuple(map(int, input().split())) for _ in range(N)]
L = [P[a - 1] for a in A]
best = 0
for x, y in P:
    d = min((x - a) ** 2 + (y - b) ** 2 for a, b in L)
    best = max(best, d)
print(best ** 0.5)
