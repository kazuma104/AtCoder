import sys


def main():
    H, W = map(int, input().split())
    w = W + 1
    grid = ["#"] * w
    for _ in range(H):
        grid += list(sys.stdin.readline().strip()) + ["#"]
    grid += ["#"] * w
    wall = bytearray(1 if c not in ".SG" else 0 for c in grid)
    step = {">": 1, "<": -1, "v": w, "^": -w}
    for i, c in enumerate(grid):
        if c in step:
            d = step[c]
            j = i + d
            while grid[j] == ".":
                wall[j] = 1
                j += d
    start, goal = grid.index("S"), grid.index("G")
    wall[start] = 1
    now = [start]
    distance = 0
    while now:
        distance += 1
        following = []
        for i in now:
            for j in (i + 1, i - 1, i + w, i - w):
                if not wall[j]:
                    if j == goal:
                        print(distance)
                        return
                    wall[j] = 1
                    following.append(j)
        now = following
    print(-1)


main()
