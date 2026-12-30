from itertools import combinations

H, W = map(int, input().split())
A = [list(map(int, input().split())) for _ in range(H)]
h, w = map(int, input().split())
B = [list(map(int, input().split())) for _ in range(h)]
ok = False
for rows in combinations(range(H), h):
    for cols in combinations(range(W), w):
        if all(A[r][c] == B[i][j] for i, r in enumerate(rows) for j, c in enumerate(cols)):
            ok = True
print("Yes" if ok else "No")
