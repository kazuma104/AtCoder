H, W, A, B = map(int, input().split())


def dfs(cell, used, a, b):
    if a < 0 or b < 0:
        return 0
    if cell == H * W:
        return 1
    if used >> cell & 1:  # もう置いてある
        return dfs(cell + 1, used, a, b)
    ways = dfs(cell + 1, used, a, b - 1)  # 半畳
    if cell % W < W - 1 and not used >> (cell + 1) & 1:  # 横向き
        ways += dfs(cell + 1, used | 1 << (cell + 1), a - 1, b)
    if cell + W < H * W:  # 縦向き
        ways += dfs(cell + 1, used | 1 << (cell + W), a - 1, b)
    return ways


print(dfs(0, 0, A, B))
