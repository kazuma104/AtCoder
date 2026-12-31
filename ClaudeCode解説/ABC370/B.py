N = int(input())
A = [[0] * (N + 1)]
for _ in range(N):
    A.append([0] + list(map(int, input().split())))
x = 1
for j in range(1, N + 1):
    x = A[max(x, j)][min(x, j)]
print(x)
