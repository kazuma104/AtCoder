N, M = map(int, input().split())
B = [list(map(int, input().split())) for _ in range(N)]
start = B[0][0]
ok = (start - 1) % 7 + M <= 7
for i in range(N):
    for j in range(M):
        if B[i][j] != start + 7 * i + j:
            ok = False
print("Yes" if ok else "No")
