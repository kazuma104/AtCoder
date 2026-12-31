def main():
    H, W = map(int, input().split())
    S = [input() for _ in range(H)]
    for i in range(H):
        for j in range(W):
            if S[i][j] == "T":
                a, b = i, j
    dirt = [[c == "#" for c in row] for row in S]
    # 長方形の中のゴミの個数（累積和）
    total = [[0] * (W + 1) for _ in range(H + 1)]
    for i in range(H):
        for j in range(W):
            total[i + 1][j + 1] = total[i][j + 1] + total[i + 1][j] - total[i][j] + dirt[i][j]
    start = (0, 0, 0, 0, 0, 0)
    seen = {start}
    now = [start]
    turn = 0
    while now:
        turn += 1
        after = []
        for x, y, u, d, l, r in now:
            for x2, y2 in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                # x がマイナスなら上へのずれ
                u2, d2, l2, r2 = max(u, -x2), max(d, x2), max(l, -y2), max(r, y2)
                top, bottom, left, right = u2, H - d2, l2, W - r2
                if top >= bottom or left >= right:
                    print(turn)
                    return
                if (total[bottom][right] - total[top][right]
                        - total[bottom][left] + total[top][left] == 0):
                    print(turn)
                    return
                i, j = a - x2, b - y2
                if top <= i < bottom and left <= j < right and dirt[i][j]:
                    continue
                state = (x2, y2, u2, d2, l2, r2)
                if state not in seen:
                    seen.add(state)
                    after.append(state)
        now = after
    print(-1)


main()
