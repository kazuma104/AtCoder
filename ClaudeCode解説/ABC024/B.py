N, T = map(int, input().split())
A = [int(input()) for _ in range(N)]
total = T
for i in range(N - 1):
    total += min(T, A[i + 1] - A[i])
print(total)
