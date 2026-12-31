H, W = map(int, input().split())
a = [list(map(int, input().split())) for _ in range(H)]

moves = []
for i in range(H):
    for j in range(W - 1):  # 右へ送る
        if a[i][j] % 2 == 1:
            a[i][j + 1] += 1
            moves.append((i + 1, j + 1, i + 1, j + 2))
for i in range(H - 1):  # 右端の列は、下へ送る
    if a[i][W - 1] % 2 == 1:
        a[i + 1][W - 1] += 1
        moves.append((i + 1, W, i + 2, W))

print(len(moves))
for move in moves:
    print(*move)
