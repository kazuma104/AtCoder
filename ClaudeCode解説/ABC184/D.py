A, B, C = map(int, input().split())
E = [[[0.0] * 101 for _ in range(101)] for _ in range(101)]
for a in range(99, A - 1, -1):
    for b in range(99, B - 1, -1):
        for c in range(99, C - 1, -1):
            s = a + b + c
            E[a][b][c] = 1 + (a * E[a + 1][b][c] + b * E[a][b + 1][c] + c * E[a][b][c + 1]) / s
print(E[A][B][C])
