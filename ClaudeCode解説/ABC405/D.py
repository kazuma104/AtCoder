import sys


def main():
    H, W = map(int, input().split())
    w = W + 2
    grid = list("#" * w + "".join("#" + input() + "#" for _ in range(H)) + "#" * w)
    now = [i for i, c in enumerate(grid) if c == "E"]
    steps = ((-w, "v"), (w, "^"), (-1, ">"), (1, "<"))
    while now:
        after = []
        for v in now:
            for d, arrow in steps:
                if grid[v + d] == ".":
                    grid[v + d] = arrow
                    after.append(v + d)
        now = after
    for i in range(1, H + 1):
        print("".join(grid[i * w + 1:i * w + 1 + W]))


main()
