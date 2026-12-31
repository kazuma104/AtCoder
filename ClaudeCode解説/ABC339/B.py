H, W, N = map(int, input().split())
g = [["."] * W for _ in range(H)]
D = [(-1, 0), (0, 1), (1, 0), (0, -1)]
x = y = d = 0
for _ in range(N):
    if g[x][y] == ".":
        g[x][y] = "#"
        d = (d + 1) % 4
    else:
        g[x][y] = "."
        d = (d - 1) % 4
    x = (x + D[d][0]) % H
    y = (y + D[d][1]) % W
for row in g:
    print("".join(row))
