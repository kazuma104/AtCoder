import sys
from math import gcd


def main():
    data = list(map(int, sys.stdin.read().split()))
    N = data[0]
    P = [data[i:i + 3] for i in range(1, 3 * N + 1, 3)]
    pairs = []
    for i in range(N):
        x1, y1, c1 = P[i]
        for j in range(i):
            pairs.append((c1 + P[j][2]) * 1000000 + i * 1000 + j)
    pairs.sort(reverse=True)  # 重みの大きい順

    first = {}  # 直線ごとの、最初の組（重みと真ん中の点）
    best = -1
    for code in pairs:
        w = code // 1000000
        x1, y1, _ = P[code // 1000 % 1000]
        x2, y2, _ = P[code % 1000]
        dx, dy = x1 - x2, y1 - y2
        g = gcd(dx, dy)
        if dx < 0 or (dx == 0 and dy < 0):
            g = -g
        dx //= g
        dy //= g
        sx, sy = x1 + x2, y1 + y2  # 真ん中の点の2倍
        line = (dx, dy, dx * sx + dy * sy)
        if line not in first:
            first[line] = (w, sx, sy)
        else:
            top, a, b = first[line]
            if (a, b) != (sx, sy) and top + w > best:
                best = top + w
    print(best)


main()
