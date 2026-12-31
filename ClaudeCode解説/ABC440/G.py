import sys


def main():
    data = sys.stdin.buffer.read().split()
    F, H, W = int(data[0]), int(data[1]), int(data[2])
    w = W + 1
    # 右と下に壁を付けて、1 列に並べる（左はしの左は、前の行の右の壁）
    room = []  # 階ごとの、マス -> 部屋の番号（壁は -1）
    coin = []  # 階ごとの、部屋のコインの合計
    for f in range(F):
        S = b"#".join(data[3 + f * H:3 + f * H + H]) + b"#" * (w + 1)
        r = [-1] * len(S)
        sums = []
        for v in range(H * w):
            if S[v] == 35 or r[v] >= 0:
                continue
            k = len(sums)
            r[v] = k
            total = 0
            stack = [v]
            while stack:
                x = stack.pop()
                total += S[x] - 48
                for y in (x - 1, x + 1, x - w, x + w):
                    if S[y] != 35 and r[y] < 0:
                        r[y] = k
                        stack.append(y)
            sums.append(total)
        room.append(r)
        coin.append(sums)
    ans = [None] * F
    plain = coin[F - 1][:]
    # late[v] = v からすぐに登ることはしないときの最大
    late = plain[:]
    for f in range(F - 2, -1, -1):
        D, X = room[f], room[f + 1]
        cd, cx = coin[f], coin[f + 1]
        cells = [v for v in range(H * w) if D[v] >= 0 and X[v] >= 0]
        n, m = len(cd), len(cx)
        # d のすぐ下の部屋の plain の、1 番目と 2 番目
        first, who, second = [0] * n, [-1] * n, [0] * n
        for v in cells:
            d, x = D[v], X[v]
            p = plain[x]
            if x == who[d]:
                continue
            if p > first[d]:
                first[d], who[d], second[d] = p, x, first[d]
            elif p > second[d]:
                second[d] = p
        # up(x -> d) の、1 番目と 2 番目
        up1, to, up2 = [0] * m, [-1] * m, [0] * m
        values = []
        for v in cells:
            d, x = D[v], X[v]
            y = second[d] if who[d] == x else first[d]
            u = cd[d] + max(cx[x] + y, plain[x])
            values.append(u)
            if d == to[x]:
                continue
            if u > up1[x]:
                up1[x], to[x], up2[x] = u, d, up1[x]
            elif u > up2[x]:
                up2[x] = u
        ans[f + 1] = [max(a, b) for a, b in zip(late, up1)]
        # 上の階へ
        new = [0] * n
        for i, v in enumerate(cells):
            d, x = D[v], X[v]
            u = up2[x] if to[x] == d else up1[x]
            best = max(late[x], u, values[i] - cd[d])
            if best > new[d]:
                new[d] = best
        late = [a + b for a, b in zip(cd, new)]
        plain = [a + b for a, b in zip(cd, first)]
    ans[0] = late
    out = []
    p = 4 + F * H
    for _ in range(int(data[3 + F * H])):
        g, a, b = int(data[p]) - 1, int(data[p + 1]) - 1, int(data[p + 2]) - 1
        p += 3
        out.append(ans[g][room[g][a * w + b]])
    print("\n".join(map(str, out)))


main()
