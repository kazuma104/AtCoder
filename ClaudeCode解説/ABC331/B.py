N, S, M, L = map(int, input().split())
best = 10 ** 9
for a in range(18):
    for b in range(14):
        for c in range(10):
            if 6 * a + 8 * b + 12 * c >= N:
                best = min(best, a * S + b * M + c * L)
print(best)
