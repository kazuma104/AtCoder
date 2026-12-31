N, K = map(int, input().split())
total = 0
for x in range(1, N + 1):
    p = 1.0
    while x < K:
        x *= 2
        p /= 2
    total += p
print(total / N)
