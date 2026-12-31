N, D = map(int, input().split())
S = [input() for _ in range(N)]
best = 0
run = 0
for day in zip(*S):
    run = run + 1 if "x" not in day else 0
    best = max(best, run)
print(best)
