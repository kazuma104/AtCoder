N, M = map(int, input().split())
best = [-1] * (M + 1)
for _ in range(N):
    c, s = map(int, input().split())
    best[c] = max(best[c], s)
print(*best[1:])
