import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    row, col, cell = {}, {}, {}
    for i in range(1, len(data), 3):
        r, c, x = data[i:i + 3]
        row[r] = row.get(r, 0) + x
        col[c] = col.get(c, 0) + x
        cell[r, c] = x
    columns = sorted(col.items(), key=lambda t: -t[1])
    ans = 0
    for r, s in row.items():
        for c, t in columns:
            x = cell.get((r, c), 0)
            ans = max(ans, s + t - x)
            if x == 0:
                break
    print(ans)


main()
