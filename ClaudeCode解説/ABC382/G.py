import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    out = []

    def tile(K, x, y):  # (縦向きか, ブロック, ブロックの中の番号)
        i, j = x // K, y // K
        vertical = (i + j) % 2
        return vertical, i, j, (x % K if vertical else y % K)

    def edges(K, t):  # (辺の座標, 回数)。ブロック (i, j) の中心は (2i+1, 2j+1)
        vertical, i, j, k = t
        x, y = 2 * i + 1, 2 * j + 1
        if vertical:
            return ((x - 1, y, k), (x + 1, y, K - 1 - k), (x, y - 1, 1), (x, y + 1, 1))
        return ((x, y - 1, k), (x, y + 1, K - 1 - k), (x - 1, y, 1), (x + 1, y, 1))

    def cheap(x1, y1, x2, y2):  # K = 2 のとき、同じ向きの辺の間
        if x1 % 2 == 1:  # 横の辺なら、縦と横を入れかえる
            x1, y1, x2, y2 = y1, x1, y2, x2
            other = 0
        else:
            other = 1
        n, m = abs(x1 - x2) // 2, abs(y1 - y2) // 2
        if n <= m:
            return 2 * m
        # 進む向きの最初のブロックの種類
        i = x1 // 2 if x2 > x1 else x1 // 2 - 1
        j = (y1 - 1) // 2
        good = (i + j) % 2 == other
        s = n - m
        return 2 * n - ((s + 1) // 2 if good else s // 2)

    steps = ((0, 0, 0), (1, 1, 1), (1, -1, 1), (-1, 1, 1), (-1, -1, 1))
    for q in range(1, len(data), 5):
        K, sx, sy, tx, ty = data[q:q + 5]
        s, t = tile(K, sx, sy), tile(K, tx, ty)
        best = 1 << 62
        if s[:3] == t[:3]:
            best = abs(s[3] - t[3])
        E, F = edges(K, s), edges(K, t)
        for x1, y1, c in E:
            for x2, y2, d in F:
                dx, dy = abs(x1 - x2), abs(y1 - y2)
                e = c + d + (dx if dx > dy else dy)
                if e < best:
                    best = e
        if K == 2:
            A = [(x + dx, y + dy, c + e) for x, y, c in E for dx, dy, e in steps]
            B = [(x + dx, y + dy, c + e) for x, y, c in F for dx, dy, e in steps]
            for x1, y1, c in A:
                for x2, y2, d in B:
                    if (x1 - x2) % 2 == 0 and c + d < best:
                        e = c + d + cheap(x1, y1, x2, y2)
                        if e < best:
                            best = e
        out.append(best)
    print("\n".join(map(str, out)))


main()
