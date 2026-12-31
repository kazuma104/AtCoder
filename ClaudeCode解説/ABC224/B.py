H, W = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]
ok = True
for i in range(H - 1):
    for j in range(W - 1):
        if A[i][j] + A[i + 1][j + 1] > A[i + 1][j] + A[i][j + 1]:
            ok = False
print("Yes" if ok else "No")
