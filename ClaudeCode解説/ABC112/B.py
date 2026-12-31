N, T = map(int, input().split())
best = 10**9
for _ in range(N):
    c, t = map(int, input().split())
    if t <= T:
        best = min(best, c)
print("TLE" if best == 10**9 else best)
