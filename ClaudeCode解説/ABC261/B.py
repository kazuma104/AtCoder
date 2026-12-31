N = int(input())
A = [input() for _ in range(N)]
ok = True
for i in range(N):
    for j in range(i):
        if A[i][j] + A[j][i] not in ("WL", "LW", "DD"):
            ok = False
print("correct" if ok else "incorrect")
