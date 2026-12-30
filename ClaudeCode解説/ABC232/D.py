H, W = map(int, input().split())
grid = [input() for _ in range(H)]
reach = [[False] * W for _ in range(H)]
reach[0][0] = True
best = 1
for i in range(H):
    for j in range(W):
        if grid[i][j] == "#":
            continue
        if (i > 0 and reach[i - 1][j]) or (j > 0 and reach[i][j - 1]):
            reach[i][j] = True
        if reach[i][j]:
            best = max(best, i + j + 1)
print(best)
