N = int(input())
best = N
i = 1
while i * i <= N:
    if N % i == 0:
        best = min(best, i + N // i - 2)
    i += 1
print(best)
