import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q, X = data[:3]
    P = data[3:3 + N]
    LOG = (N - 1).bit_length()
    SIZE = 1 << LOG
    count = [0] * (2 * SIZE)  # 1 の個数
    lazy = [-1] * (2 * SIZE)  # 全部を 0 か 1 にする予定（-1 はなし）
    width = [1] * (2 * SIZE)
    for i, p in enumerate(P):
        count[SIZE + i] = 1 if p < X else 0
    for i in range(SIZE - 1, 0, -1):
        count[i] = count[2 * i] + count[2 * i + 1]
        width[i] = 2 * width[2 * i]

    def push(i):  # 予定を子に伝える
        x = lazy[i]
        if x >= 0:
            for c in (2 * i, 2 * i + 1):
                count[c] = width[c] * x
                lazy[c] = x
            lazy[i] = -1

    def get(l, r):  # l 〜 r-1 番目の 1 の個数
        l += SIZE
        r += SIZE
        for h in range(LOG, 0, -1):
            push(l >> h)
            push((r - 1) >> h)
        total = 0
        while l < r:
            if l & 1:
                total += count[l]
                l += 1
            if r & 1:
                r -= 1
                total += count[r]
            l >>= 1
            r >>= 1
        return total

    def fill(l, r, x):  # l 〜 r-1 番目を全部 x にする
        if l >= r:
            return
        l += SIZE
        r += SIZE
        first, last = l, r - 1
        for h in range(LOG, 0, -1):
            push(first >> h)
            push(last >> h)
        while l < r:
            if l & 1:
                count[l] = width[l] * x
                lazy[l] = x
                l += 1
            if r & 1:
                r -= 1
                count[r] = width[r] * x
                lazy[r] = x
            l >>= 1
            r >>= 1
        for h in range(1, LOG + 1):
            for i in (first >> h, last >> h):
                if lazy[i] < 0:
                    count[i] = count[2 * i] + count[2 * i + 1]

    place = P.index(X)
    for i in range(3 + N, 3 + N + 3 * Q, 3):
        l, r = data[i + 1] - 1, data[i + 2]
        c = get(l, r)
        inside = l <= place < r
        if data[i] == 1:
            fill(l, l + c, 1)
            fill(l + c, r, 0)
            if inside:
                place = l + c
        else:
            fill(l, r - c, 0)
            fill(r - c, r, 1)
            if inside:
                place = r - c - 1
    print(place + 1)


main()
