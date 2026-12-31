H, W = map(int, input().split())
G = [input() for _ in range(H)]
move = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
seen = [[False] * W for _ in range(H)]
i = j = 0
while True:
    if seen[i][j]:
        print(-1)
        break
    seen[i][j] = True
    di, dj = move[G[i][j]]
    if not (0 <= i + di < H and 0 <= j + dj < W):
        print(i + 1, j + 1)
        break
    i += di
    j += dj
