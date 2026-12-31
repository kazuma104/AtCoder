N, K = map(int, input().split())
x = list(map(int, input().split()))

best = float("inf")
for i in range(N - K + 1):
    l, r = x[i], x[i + K - 1]
    best = min(best, min(abs(l), abs(r)) + (r - l))
print(best)
