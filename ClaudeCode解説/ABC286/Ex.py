import sys
from math import hypot


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    points = [(data[i], data[i + 1]) for i in range(1, 2 * N + 5, 2)]
    S, T = points[N], points[N + 1]

    def distance(p, q):
        return hypot(p[0] - q[0], p[1] - q[1])

    def half(points):  # 凸包の半分
        hull = []
        for x, y in points:
            while len(hull) >= 2:
                (a, b), (c, d) = hull[-2], hull[-1]
                if (c - a) * (y - b) - (d - b) * (x - a) > 0:
                    break
                hull.pop()
            hull.append((x, y))
        return hull[:-1]

    points = sorted(set(points))
    hull = half(points) + half(points[::-1])
    if S == T or S not in hull or T not in hull:
        print(distance(S, T))
        return
    i, j = sorted((hull.index(S), hull.index(T)))
    lengths = [distance(hull[k - 1], hull[k]) for k in range(len(hull))]
    one = sum(lengths[i + 1:j + 1])  # i から j まで
    print(min(one, sum(lengths) - one))


main()
