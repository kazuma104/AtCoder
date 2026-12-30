K = int(input())
sx, sy = map(int, input().split())
tx, ty = map(int, input().split())


def big_tiles(x, y):  # (かたまりの位置, そこまでの金額)
    i, j = x // K, y // K
    if (i + j) % 2 == 1:
        return [(i, j, 0)]
    a, b = x % K, y % K
    return [(i - 1, j, a + 1), (i + 1, j, K - a), (i, j - 1, b + 1), (i, j + 1, K - b)]


best = abs(sx - tx) + abs(sy - ty)
for a, b, c in big_tiles(sx, sy):
    for d, e, f in big_tiles(tx, ty):
        dx, dy = abs(a - d), abs(b - e)
        if dx < dy:
            dx, dy = dy, dx
        best = min(best, c + f + 2 * dy + (dx - dy) // 2 * min(4, K + 1))
print(best)
