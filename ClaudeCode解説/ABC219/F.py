S = input()
K = int(input())
step = {"L": (-1, 0), "R": (1, 0), "U": (0, -1), "D": (0, 1)}
x = y = 0
points = set()
for c in S:
    x += step[c][0]
    y += step[c][1]
    points.add((x, y))
a, b = x, y

if a == b == 0:
    points.add((0, 0))
    print(len(points))
else:
    if a == 0:  # x と y を入れ替える
        a, b = b, a
        points = {(y, x) for x, y in points}
    if a < 0:  # 左右を反転する
        a = -a
        points = {(-x, y) for x, y in points}
    lines = {}
    for x, y in points:
        q = x // a
        lines.setdefault((x - q * a, y - q * b), []).append(q)

    ans = 0
    for qs in lines.values():
        qs.sort()
        ans += K  # 最後の点の分
        for p, q in zip(qs, qs[1:]):
            ans += min(K, q - p)
    # 最初のマス (0, 0) が、もう数えられているか
    if not any(q <= 0 < q + K for q in lines.get((0, 0), [])):
        ans += 1
    print(ans)
