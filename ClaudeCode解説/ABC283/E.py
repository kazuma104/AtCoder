def main():
    H, W = map(int, input().split())
    full = (1 << W) - 1
    rows = []
    for _ in range(H):
        x = int(input().replace(" ", ""), 2)
        rows.append((x, x ^ full))  # そのまま、反転

    def ok(up, x, down):  # x の行に孤立したマスがないか
        differ = x ^ (x >> 1)  # 左隣と違うビット
        same = ~differ & (full >> 1)  # 左隣と同じ
        same |= same << 1  # 右隣と同じ
        if up is not None:
            same |= ~(x ^ up)
        if down is not None:
            same |= ~(x ^ down)
        return same & full == full

    INF = 10**9
    dp = {(None, 0): 0, (None, 1): 1}
    for i in range(1, H + 1):
        new = {}
        for (a, b), cost in dp.items():
            up = None if a is None else rows[i - 2][a]
            for c in ((0, 1) if i < H else (None,)):
                down = None if c is None else rows[i][c]
                if ok(up, rows[i - 1][b], down):
                    t = cost + (c or 0)
                    if t < new.get((b, c), INF):
                        new[b, c] = t
        dp = new
    print(min(dp.values(), default=-1))


main()
