N, X = map(int, input().split())
total = 0
ans = -1
for i in range(1, N + 1):
    V, P = map(int, input().split())
    total += V * P
    if total > 100 * X:
        ans = i
        break
print(ans)
