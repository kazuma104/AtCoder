N = int(input())
A = [[0] * N for _ in range(N)]
r = 0
c = (N - 1) // 2
A[r][c] = 1
for k in range(2, N * N + 1):
    a = (r - 1) % N
    b = (c + 1) % N
    if A[a][b] != 0:
        a = (r + 1) % N
        b = c
    A[a][b] = k
    r = a
    c = b
for row in A:
    print(*row)
