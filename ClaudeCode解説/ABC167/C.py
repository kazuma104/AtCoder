N, M, X = map(int, input().split())
books = [list(map(int, input().split())) for _ in range(N)]

best = -1
for state in range(1 << N):
    total = [0] * (M + 1)  # [値段, 理解度1, 理解度2, ...]
    for i in range(N):
        if state >> i & 1:
            total = [t + b for t, b in zip(total, books[i])]
    if min(total[1:]) >= X and (best == -1 or total[0] < best):
        best = total[0]
print(best)
