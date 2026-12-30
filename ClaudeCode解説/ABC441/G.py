import sys


def main():
    NONE = -(10**17)  # 皿がないしるし
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    height = N.bit_length()
    size = 1 << height
    front = [0] * (2 * size)
    back = [NONE] * (2 * size)
    turn = [0] * (2 * size)
    plus = [0] * (2 * size)

    def apply(v, t, x):  # 区間 v 全体に、「t のひっくり返し、その後 x 個置く」
        if t == 0:
            front[v] += x
            plus[v] += x
            return
        f, b = front[v], back[v]
        f = f if f < 0 else 0  # 食べる
        if t == 1:
            front[v] = f + x
            turn[v] = turn[v] or 1
        else:
            front[v] = b + x
            back[v] = f
            turn[v] = 1 if turn[v] == 2 else 2
        plus[v] = x

    out = []
    p = 2
    for _ in range(Q):
        kind, l, r = data[p], data[p + 1] - 1 + size, data[p + 2] + size
        p += 3
        # 両はしの上にある区間の情報を、上から順に、下へ伝える
        for i in range(height, 0, -1):
            for v in (l >> i, (r - 1) >> i):
                if turn[v] or plus[v]:
                    t, x = turn[v], plus[v]
                    apply(2 * v, t, x)
                    apply(2 * v + 1, t, x)
                    turn[v] = plus[v] = 0
        a, b = l, r
        if kind == 3:
            best = 0
            while a < b:
                if a & 1:
                    if front[a] > best:
                        best = front[a]
                    a += 1
                if b & 1:
                    b -= 1
                    if front[b] > best:
                        best = front[b]
                a >>= 1
                b >>= 1
            out.append(best)
            continue
        if kind == 1:
            t, x = 0, data[p]
            p += 1
        else:
            t, x = 2, 0
        while a < b:
            if a & 1:
                apply(a, t, x)
                a += 1
            if b & 1:
                b -= 1
                apply(b, t, x)
            a >>= 1
            b >>= 1
        # 上の区間を計算し直す
        for i in range(1, height + 1):
            for v in (l >> i, (r - 1) >> i):
                if turn[v] == 0 and plus[v] == 0:
                    y, z = front[2 * v], front[2 * v + 1]
                    front[v] = y if y > z else z
                    y, z = back[2 * v], back[2 * v + 1]
                    back[v] = y if y > z else z
    print("\n".join(map(str, out)))


main()
