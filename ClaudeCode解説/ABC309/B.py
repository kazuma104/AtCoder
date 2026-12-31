N = int(input())
A = [input() for _ in range(N)]
P = []
for i in range(N - 1):
    P.append((0, i))
for i in range(N - 1):
    P.append((i, N - 1))
for i in range(N - 1, 0, -1):
    P.append((N - 1, i))
for i in range(N - 1, 0, -1):
    P.append((i, 0))
B = [list(row) for row in A]
for k in range(len(P)):
    x, y = P[k]
    a, b = P[k - 1]
    B[x][y] = A[a][b]
for row in B:
    print("".join(row))
