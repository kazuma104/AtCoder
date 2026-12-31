H, W, X, Y = map(int, input().split())
S = [input() for _ in range(H)]
ans = 1
for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
    x = X - 1 + dx
    y = Y - 1 + dy
    while 0 <= x < H and 0 <= y < W and S[x][y] == ".":
        ans += 1
        x += dx
        y += dy
print(ans)
