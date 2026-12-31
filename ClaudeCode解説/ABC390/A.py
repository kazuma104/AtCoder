A = list(map(int, input().split()))
ok = False
for i in range(4):
    B = A[:]
    B[i], B[i + 1] = B[i + 1], B[i]
    if B == [1, 2, 3, 4, 5]:
        ok = True
print("Yes" if ok else "No")
