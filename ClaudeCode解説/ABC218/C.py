N = int(input())
S = [input() for _ in range(N)]
T = [input() for _ in range(N)]


def shape(grid):
    cells = [(i, j) for i in range(N) for j in range(N) if grid[i][j] == "#"]
    top = min(i for i, j in cells)
    left = min(j for i, j in cells)
    return {(i - top, j - left) for i, j in cells}


goal = shape(T)
answer = "No"
for _ in range(4):
    if shape(S) == goal:
        answer = "Yes"
    S = list(zip(*S[::-1]))  # 90度回転
print(answer)
