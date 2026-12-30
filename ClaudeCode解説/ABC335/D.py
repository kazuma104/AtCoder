N = int(input())
grid = [[0] * N for _ in range(N)]
moves = [(0, 1), (1, 0), (0, -1), (-1, 0)]
i = j = d = 0
for number in range(1, N * N + 1):
    grid[i][j] = number
    if number == N * N:
        grid[i][j] = "T"
        break
    a, b = i + moves[d][0], j + moves[d][1]
    if not (0 <= a < N and 0 <= b < N and grid[a][b] == 0):
        d = (d + 1) % 4  # 右に曲がる
        a, b = i + moves[d][0], j + moves[d][1]
    i, j = a, b
for row in grid:
    print(*row)
