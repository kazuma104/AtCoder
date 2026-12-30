N = int(input())
H = list(map(int, input().split()))
best = now = 0
for i in range(N - 1):
    if H[i + 1] <= H[i]:
        now += 1
        best = max(best, now)
    else:
        now = 0
print(best)
