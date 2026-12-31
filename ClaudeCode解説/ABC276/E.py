def main():
    H, W = map(int, input().split())
    # 周りを障害物で囲んで、1 列に並べる
    grid = "#" * (W + 2)
    for _ in range(H):
        grid += "#" + input() + "#"
    grid += "#" * (W + 2)
    s = grid.index("S")
    free = [c == "." for c in grid]
    moves = (1, -1, W + 2, -W - 2)
    for d in moves:
        start = s + d
        if grid[start] != ".":
            continue
        if not free[start]:  # 前の隣のマスから来られた
            print("Yes")
            return
        free[start] = False
        stack = [start]
        while stack:
            v = stack.pop()
            for e in moves:
                if free[v + e]:
                    free[v + e] = False
                    stack.append(v + e)
    print("No")


main()
