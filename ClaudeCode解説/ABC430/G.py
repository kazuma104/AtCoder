import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]

    # セグメント木（集合 1〜N を、葉 size + 1 〜 size + N に置く）
    size = 1
    while size < N + 2:
        size *= 2
    ONE = 1 << 20
    LOW = -(1 << 60)
    best = [LOW] * (2 * size)
    lazy = [0] * (2 * size)
    for i in range(1, N + 1):
        best[size + i] = 1  # 最大 0、個数 1

    def join(x, y):
        if x >> 20 == y >> 20:
            return x + (y & ONE - 1)
        return x if x > y else y

    for v in range(size - 1, 0, -1):
        best[v] = join(best[2 * v], best[2 * v + 1])

    def add(l, r, z):  # l 以上 r 以下の集合の要素数に足す
        l += size - 1
        r += size + 1
        while l ^ r != 1:
            if l & 1 == 0:
                best[l ^ 1] += z
                lazy[l ^ 1] += z
            if r & 1:
                best[r ^ 1] += z
                lazy[r ^ 1] += z
            l >>= 1
            r >>= 1
            best[l] = join(best[2 * l], best[2 * l + 1]) + lazy[l]
            best[r] = join(best[2 * r], best[2 * r + 1]) + lazy[r]
        while l > 1:
            l >>= 1
            best[l] = join(best[2 * l], best[2 * l + 1]) + lazy[l]

    def ask(l, r):
        l += size - 1
        r += size + 1
        a = b = LOW
        while l ^ r != 1:
            if l & 1 == 0:
                a = join(a, best[l ^ 1])
            if r & 1:
                b = join(b, best[r ^ 1])
            l >>= 1
            r >>= 1
            a += lazy[l]
            b += lazy[r]
        a = join(a, b)
        while l > 1:
            l >>= 1
            a += lazy[l]
        return a

    # 切れ目の場所。段ごとに 32 個のビットを 1 つの整数にまとめる
    width = N + 2
    words = [(width >> 5) + 1, (width >> 10) + 1, (width >> 15) + 1, 1]
    bits = [[0] * (61 * w) for w in words]
    before = [bytearray(width) for _ in range(61)]  # 切れ目のすぐ左に、x があるか

    def put(x, p):
        for h in range(4):
            bits[h][x * words[h] + (p >> 5)] |= 1 << (p & 31)
            p >>= 5

    def remove(x, p):
        for h in range(4):
            k = x * words[h] + (p >> 5)
            bits[h][k] &= ~(1 << (p & 31))
            if bits[h][k]:
                return
            p >>= 5

    def find(x, p):  # p 以上の、最初の切れ目（N + 1 には必ずある）
        h = 0
        while True:
            w = bits[h][x * words[h] + (p >> 5)] >> (p & 31)
            if w:
                break
            p = (p >> 5) + 1
            h += 1
        p += (w & -w).bit_length() - 1
        while h:
            h -= 1
            w = bits[h][x * words[h] + p]
            p = p << 5 | (w & -w).bit_length() - 1
        return p

    for x in range(1, 61):
        put(x, N + 1)
    out = []
    p = 2
    for _ in range(Q):
        kind, l, r = data[p], data[p + 1], data[p + 2]
        if kind == 3:
            p += 3
            a = ask(l, r)
            out.append(f"{a >> 20} {a & ONE - 1}")
            continue
        x = data[p + 3]
        p += 4
        r += 1  # 右はしの次
        want = 2 - kind  # 1 なら入れる、0 なら除く
        z = ONE if want else -ONE
        state = before[x]
        left_cut = find(x, l) == l
        i = l
        while i < r:
            j = find(x, i + 1)  # i から j の手前までは、同じ状態
            now = state[j]
            if i == l:
                left = 1 - now if left_cut else now  # l のすぐ左の状態
            if now != want:
                add(i, min(j, r) - 1, z)
            if j < r:
                remove(x, j)
            i = j
        # r の切れ目
        if j > r:
            if now != want:
                put(x, r)
                state[r] = want
        else:
            state[r] = want
            if now != want and r <= N:
                remove(x, r)
        # l の切れ目
        if l > 1 and left != want:
            put(x, l)
            state[l] = left
        elif left_cut:
            remove(x, l)
    print("\n".join(out))


main()
