N, M = map(int, input().split())
A = [input() for _ in range(N)]
B = [input() for _ in range(M)]
found = False
for i in range(N - M + 1):
    for j in range(N - M + 1):
        if all(A[i + k][j:j + M] == B[k] for k in range(M)):
            found = True
print("Yes" if found else "No")
