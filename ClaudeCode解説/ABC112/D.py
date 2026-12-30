N, M = map(int, input().split())

best = 1
i = 1
while i * i <= M:
    if M % i == 0:
        for d in (i, M // i):  # 約数の組
            if d * N <= M:
                best = max(best, d)
    i += 1
print(best)
