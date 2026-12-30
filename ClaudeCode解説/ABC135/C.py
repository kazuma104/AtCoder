N = int(input())
A = list(map(int, input().split()))
B = list(map(int, input().split()))

total = 0
for i in range(N):
    first = min(A[i], B[i])
    second = min(A[i + 1], B[i] - first)
    A[i + 1] -= second
    total += first + second
print(total)
