import sys
from bisect import bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    P = [(data[2 * i + 1], data[2 * i + 2]) for i in range(N)]
    # 一番左（同じなら下）から始めて、反時計回り
    s = P.index(min(P))
    P = P[s:] + P[:s] + [P[s]]
    left = P[0][0]
    right = max(x for x, y in P)
    i = next(k for k, p in enumerate(P) if p[0] == right)
    lower = P[:i + 1]
    if P[i + 1][0] == right:  # 右端が縦の辺
        i += 1
    upper = P[i:][::-1]  # 左から右へ
    if upper[1][0] == left:  # 左端が縦の辺
        upper = upper[1:]
    lower_x = [x for x, y in lower]
    upper_x = [x for x, y in upper]

    def side(line, xs, a, b):  # 折れ線より上なら正、下なら負
        k = min(bisect_right(xs, a), len(xs) - 1)
        x1, y1 = line[k - 1]
        x2, y2 = line[k]
        return (x2 - x1) * (b - y1) - (y2 - y1) * (a - x1)

    out = []
    pos = 2 * N + 2
    for _ in range(data[2 * N + 1]):
        a, b = data[pos], data[pos + 1]
        pos += 2
        if a < left or a > right:
            out.append("OUT")
            continue
        low = side(lower, lower_x, a, b)
        high = side(upper, upper_x, a, b)
        if low < 0 or high > 0:
            out.append("OUT")
        elif low == 0 or high == 0 or a == left or a == right:
            out.append("ON")
        else:
            out.append("IN")
    print("\n".join(out))


main()
