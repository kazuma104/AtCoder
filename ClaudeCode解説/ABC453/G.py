import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, Q = data[0], data[1], data[2]
    height = M.bit_length()
    left, right, total = [0], [0], [0]
    root = [0] * (N + 1)

    def change(v, i, z):  # 木 v の i 番目を z にした、新しい木の根
        path = []
        for h in range(height - 1, -1, -1):
            path.append(v)
            v = right[v] if i >> h & 1 else left[v]
        new = len(total)
        left.append(0)
        right.append(0)
        total.append(z)
        for h in range(height):
            v = path.pop()
            if i >> h & 1:
                a, b = left[v], new
            else:
                a, b = new, right[v]
            new = len(total)
            left.append(a)
            right.append(b)
            total.append(total[a] + total[b])
        return new

    def ask(v, n):  # 先頭から n 個の合計
        s = 0
        for h in range(height - 1, -1, -1):
            if n >> h & 1:
                s += total[left[v]]
                v = right[v]
            else:
                v = left[v]
        return s

    out = []
    p = 3
    for _ in range(Q):
        kind, x, y = data[p], data[p + 1], data[p + 2]
        p += 3
        if kind == 1:
            root[x] = root[y]
        elif kind == 2:
            root[x] = change(root[x], y - 1, data[p])
            p += 1
        else:
            r = data[p]
            p += 1
            out.append(ask(root[x], r) - ask(root[x], y - 1))
    print("\n".join(map(str, out)))


main()
