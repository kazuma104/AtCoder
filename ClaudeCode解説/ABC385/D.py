import sys
from bisect import bisect_left


def main():
    data = sys.stdin.read().split()
    N, M, x, y = map(int, data[:4])
    column, row = {}, {}  # x -> [(y, 家の番号)]、y -> [(x, 家の番号)]
    for i in range(N):
        a, b = int(data[4 + 2 * i]), int(data[5 + 2 * i])
        column.setdefault(a, []).append((b, i))
        row.setdefault(b, []).append((a, i))
    for table in (column, row):
        for key, line in table.items():
            line.sort()
            # (座標, 家の番号, まだ見ていない次の場所)
            table[key] = ([p for p, i in line], [i for p, i in line], list(range(len(line) + 1)))
    seen = [False] * N

    def visit(line, low, high):
        if line is None:
            return
        place, house, after = line
        k = bisect_left(place, low)
        while True:
            while after[k] != k:  # 見た家を飛ばす
                after[k] = after[after[k]]
                k = after[k]
            if k == len(place) or place[k] > high:
                return
            seen[house[k]] = True
            after[k] = k + 1

    p = 4 + 2 * N
    for i in range(p, p + 2 * M, 2):
        d, c = data[i], int(data[i + 1])
        if d == "U":
            visit(column.get(x), y, y + c)
            y += c
        elif d == "D":
            visit(column.get(x), y - c, y)
            y -= c
        elif d == "L":
            visit(row.get(y), x - c, x)
            x -= c
        else:
            visit(row.get(y), x, x + c)
            x += c
    print(x, y, sum(seen))


main()
