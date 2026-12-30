N, M, K = map(int, input().split())
A = list(map(int, input().split()))
eaten = [0] * N
total = 0
for i in range(N):
    if i >= M:
        total -= eaten[i - M]
    if total + A[i] <= K:
        eaten[i] = A[i]
        total += A[i]
        print("Yes")
    else:
        print("No")
