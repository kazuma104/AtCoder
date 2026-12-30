import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:N + 1]
    Q = data[N + 1]
    pos = [0] * (N + 1)
    for i, a in enumerate(A):
        pos[a] = i
    # 要素は値 1〜N で表す。0 は端
    next_p, prev_p = [0] * (N + 1), [0] * (N + 1)
    next_v, prev_v = [0] * (N + 1), [0] * (N + 1)

    def build(items):  # items は値の小さい順。[先頭, 末尾, 最小, 最大, 個数] を返す
        if not items:
            return [0, 0, 0, 0, 0]
        p = 0
        for v in items:
            prev_v[v] = p
            next_v[p] = v
            p = v
        next_v[p] = 0
        order = sorted(items, key=pos.__getitem__)
        p = 0
        for v in order:
            prev_p[v] = p
            next_p[p] = v
            p = v
        next_p[p] = 0
        return [order[0], order[-1], items[0], items[-1], len(items)]

    def remove(info, items):
        for v in items:
            a, b = prev_p[v], next_p[v]
            if a:
                next_p[a] = b
            else:
                info[0] = b
            if b:
                prev_p[b] = a
            else:
                info[1] = a
            a, b = prev_v[v], next_v[v]
            if a:
                next_v[a] = b
            else:
                info[2] = b
            if b:
                prev_v[b] = a
            else:
                info[3] = a
        info[4] -= len(items)

    lists = [build(list(range(1, N + 1)))]
    out = []
    for q in range(N + 2, N + 2 + 3 * Q, 3):
        t, s, x = data[q:q + 3]
        info = lists[s]
        size = info[4]
        small = []
        if t == 1:
            x = min(x, size)
            front = x <= size - x  # 残る部分の方が小さいか
            if front:
                v = info[0]
                for _ in range(x):
                    small.append(v)
                    v = next_p[v]
            else:
                v = info[1]
                for _ in range(size - x):
                    small.append(v)
                    v = prev_p[v]
        else:
            a, b = info[2], info[3]
            low, high = [], []
            while True:
                if a == 0 or a > x:  # 残る部分を全部見た
                    front, small = True, low
                    break
                if b == 0 or b <= x:  # 取り出す部分を全部見た
                    front, small = False, high
                    break
                low.append(a)
                high.append(b)
                a, b = next_v[a], prev_v[b]
        small.sort()
        remove(info, small)
        new = build(small)
        if front:  # 小さい方が s 番に残る
            lists[s] = new
            lists.append(info)
        else:
            lists.append(new)
        out.append(lists[-1][4])
    print("\n".join(map(str, out)))


main()
