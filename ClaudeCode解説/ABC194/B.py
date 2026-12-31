N = int(input())
P = [tuple(map(int, input().split())) for _ in range(N)]
best = min(a + b for a, b in P)
for i in range(N):
    a = P[i][0]
    for j in range(N):
        if i != j:
            t = max(a, P[j][1])
            if t < best:
                best = t
print(best)
