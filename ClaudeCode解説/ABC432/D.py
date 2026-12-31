import sys


def main():
    N, X, Y = map(int, input().split())
    rects = [(0, X - 1, 0, Y - 1)]  # (左, 右, 下, 上)
    for _ in range(N):
        c, a, b = input().split()
        a, b = int(a), int(b)
        new = []
        for x1, x2, y1, y2 in rects:
            if c == "X":
                if x1 < a:
                    new.append((x1, min(x2, a - 1), y1 - b, y2 - b))
                if x2 >= a:
                    new.append((max(x1, a), x2, y1 + b, y2 + b))
            else:
                if y1 < a:
                    new.append((x1 - b, x2 - b, y1, min(y2, a - 1)))
                if y2 >= a:
                    new.append((x1 + b, x2 + b, max(y1, a), y2))
        rects = new
    n = len(rects)
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for turn in range(2):
        left, right = {}, {}  # 境目の座標 -> そこで終わる / 始まる長方形
        for i, (x1, x2, y1, y2) in enumerate(rects):
            if turn == 1:
                x1, x2, y1, y2 = y1, y2, x1, x2
            left.setdefault(x2 + 1, []).append((y1, y2, i))
            right.setdefault(x1, []).append((y1, y2, i))
        for x, P in left.items():
            if x not in right:
                continue
            P.sort()
            R = sorted(right[x])
            i = j = 0
            while i < len(P) and j < len(R):
                if max(P[i][0], R[j][0]) <= min(P[i][1], R[j][1]):
                    parent[find(P[i][2])] = find(R[j][2])
                if P[i][1] < R[j][1]:  # 先に終わる方を進める
                    i += 1
                else:
                    j += 1
    area = {}
    for i, (x1, x2, y1, y2) in enumerate(rects):
        r = find(i)
        area[r] = area.get(r, 0) + (x2 - x1 + 1) * (y2 - y1 + 1)
    print(len(area))
    print(*sorted(area.values()))


main()
