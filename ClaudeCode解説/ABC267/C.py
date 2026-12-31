N, M = map(int, input().split())
A = list(map(int, input().split()))
total = sum(A[:M])
score = sum((i + 1) * A[i] for i in range(M))
best = score
for i in range(M, N):
    score += M * A[i] - total
    total += A[i] - A[i - M]
    best = max(best, score)
print(best)
