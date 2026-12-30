N = int(input())
A = [0] + list(map(int, input().split())) + [0]

total = sum(abs(A[i + 1] - A[i]) for i in range(N + 1))
for i in range(1, N + 1):
    before = abs(A[i] - A[i - 1]) + abs(A[i + 1] - A[i])
    after = abs(A[i + 1] - A[i - 1])
    print(total - before + after)
