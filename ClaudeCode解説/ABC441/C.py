N, K, X = map(int, input().split())
A = sorted(map(int, input().split()), reverse=True)
total = 0
for i in range(N - K, N):
    total += A[i]
    if total >= X:
        print(i + 1)
        break
else:
    print(-1)
