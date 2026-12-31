N = int(input())
best = -1
for _ in range(N):
    A, P, X = map(int, input().split())
    if X > A and (best == -1 or P < best):
        best = P
print(best)
