import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    out = []

    def side(x1, y1, x2, y2, B, K):
        # (x1, y1), (x2, y2) がどちらも縦の大通りの上にあるときの時間
        dx, dy = abs(x1 - x2), abs(y1 - y2)
        if dx == 0 or y1 // B != y2 // B or y1 % B == 0 or y2 % B == 0:
            return dx + dy
        a, b = y1 % B, y2 % B
        around = min(a + b, 2 * B - a - b) + dx  # 上か下を回る
        across = K * dx + dy  # ブロックの中を横切る
        return min(around, across)

    def road(p, q, B, K):  # 大通りの上の 2 点の間
        if p[0] % B == 0 and q[0] % B == 0:
            return side(p[0], p[1], q[0], q[1], B, K)
        if p[1] % B == 0 and q[1] % B == 0:
            return side(p[1], p[0], q[1], q[0], B, K)
        return abs(p[0] - q[0]) + abs(p[1] - q[1])

    def exits(x, y, B, K):  # 大通りへの出口と、そこまでの時間
        a, b = x % B, y % B
        if a == 0 or b == 0:
            return [(x, y, 0)]
        return [(x - a, y, K * a), (x + B - a, y, K * (B - a)),
                (x, y - b, K * b), (x, y + B - b, K * (B - b))]

    for i in range(1, len(data), 6):
        B, K, sx, sy, gx, gy = data[i:i + 6]
        best = K * (abs(sx - gx) + abs(sy - gy))
        goals = exits(gx, gy, B, K)
        for p in exits(sx, sy, B, K):
            for q in goals:
                t = p[2] + q[2] + road(p, q, B, K)
                if t < best:
                    best = t
        out.append(best)
    print("\n".join(map(str, out)))


main()
