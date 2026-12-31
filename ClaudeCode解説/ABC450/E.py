import sys


def main():
    data = sys.stdin.read().split()
    base = [None, data[0], data[1]]
    # start[i][c][n] = base[i] の先頭 n 文字の中の、文字 c の個数
    start = [None]
    for s in base[1:]:
        table = []
        for c in "abcdefghijklmnopqrstuvwxyz":
            t = [0]
            for x in s:
                t.append(t[-1] + (x == c))
            table.append(t)
        start.append(table)
    length = [0, len(base[1]), len(base[2])]
    count = [[0, start[1][c][-1], start[2][c][-1]] for c in range(26)]
    while length[-1] < 10**18:
        length.append(length[-1] + length[-2])
        for c in range(26):
            count[c].append(count[c][-1] + count[c][-2])
    top = len(length) - 1

    def ask(n, c):
        total = 0
        cnt = count[c]
        i = top
        while i > 2:
            if n > length[i - 1]:
                total += cnt[i - 1]
                n -= length[i - 1]
                i -= 2
            else:
                i -= 1
        return total + start[i][c][n]

    out = []
    for q in range(3, len(data), 3):
        l, r, c = int(data[q]), int(data[q + 1]), ord(data[q + 2]) - 97
        out.append(ask(r, c) - ask(l - 1, c))
    print("\n".join(map(str, out)))


main()
