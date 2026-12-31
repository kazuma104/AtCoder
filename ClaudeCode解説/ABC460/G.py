import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    W = [0] + data[2:2 + N]
    C = [0] + data[2 + N:2 + 2 * N]
    graph = [[] for _ in range(N + 1)]
    p = 2 + 2 * N
    for i in range(p, p + 2 * N - 2, 2):
        graph[data[i]].append(data[i + 1])
        graph[data[i + 1]].append(data[i])
    p += 2 * N - 2
    parent = [0] * (N + 1)
    order = [1]
    for v in order:
        for u in graph[v]:
            if u != parent[v]:
                parent[u] = v
                order.append(u)
    size = [1] * (N + 1)
    size[0] = 0
    heavy = [0] * (N + 1)
    for v in reversed(order):
        q = parent[v]
        size[q] += size[v]
        if heavy[q] == 0 or size[v] > size[heavy[q]]:
            heavy[q] = v
    place = [0] * (N + 1)  # 重い道が続いて並ぶ番号（1 から）
    above = [0] * (N + 2)  # 番号ごとの、重い道の一番上の親の番号
    top = [0] * (N + 2)  # 番号ごとの、重い道の一番上の番号
    k = 1
    for v in order:
        if v == 1 or heavy[parent[v]] != v:
            t = k
            a = place[parent[v]]
            while v:
                place[v] = k
                top[k] = t
                above[k] = a
                k += 1
                v = heavy[v]
    color = [0] * (N + 2)
    for v in range(1, N + 1):
        color[place[v]] = C[v]

    # しるしの木
    levels = []
    n = N + 2
    while True:
        n = n // 60 + 1
        levels.append([0] * n)
        if n == 1:
            break

    def flip(i):  # 場所 i のしるしを逆にする
        for level in levels:
            i, r = i // 60, i % 60
            old = level[i]
            level[i] = old ^ (1 << r)
            if old != 0 and level[i] != 0:
                return

    def before(i):  # i 以前の最後のしるし
        i += 1
        for h in range(len(levels)):
            i, r = i // 60, i % 60
            x = levels[h][i] & ((1 << r) - 1)
            if x:
                i = i * 60 + x.bit_length() - 1
                while h:
                    h -= 1
                    i = i * 60 + levels[h][i].bit_length() - 1
                return i

    def after(i):  # i より後の最初のしるし
        for h in range(len(levels)):
            i, r = i // 60, i % 60
            x = levels[h][i] >> r >> 1
            if x:
                i = i * 60 + r + (x & -x).bit_length()
                while h:
                    h -= 1
                    x = levels[h][i]
                    i = i * 60 + (x & -x).bit_length() - 1
                return i

    for i in range(1, N + 1):
        if top[i] == i or color[i] != color[i - 1]:
            flip(i)
    flip(N + 1)

    # part の最初の値と、BIT
    part = [[0] * (N + 1), [0] * (N + 1)]
    total = [0] * (N + 1)  # 頂点ごとの、自分の色での合計
    for v in reversed(order):
        c = C[v]
        i = place[v]
        part[0][i] += W[v]
        part[1][i] += W[v]
        s = part[c][i]
        u = heavy[v]
        if u and C[u] == c:
            s += total[u]
        total[v] = s
        if top[i] == i and v != 1:
            part[c][above[i]] += s
    for bit in part:
        for i in range(1, N + 1):
            j = i + (i & -i)
            if j <= N:
                bit[j] += bit[i]

    def add(c, i, x):
        bit = part[c]
        while i <= N:
            bit[i] += x
            i += i & -i

    def down(c, i):  # 番号 i から下へ、色 c（i の色）が続く範囲の合計
        bit = part[c]
        j = after(i) - 1
        i -= 1
        s = 0
        while j > i:
            s += bit[j]
            j &= j - 1
        while i > j:
            s -= bit[i]
            i &= i - 1
        return s

    def spread(c, i, x):  # 番号 i の合計が x 増えたことを、上へ伝える
        while color[i] == c:
            t = top[i]
            if before(i) != t:
                return
            i = above[t]
            if i == 0:
                return
            add(c, i, x)

    out = []
    for _ in range(Q):
        kind, i = data[p], place[data[p + 1]]
        p += 2
        c = color[i]
        if kind == 1:
            spread(c, i, -down(c, i))
            color[i] = 1 - c
            if top[i] != i:
                flip(i)
            if i < N and top[i + 1] != i + 1:
                flip(i + 1)
            spread(1 - c, i, down(1 - c, i))
        elif kind == 2:
            x = data[p]
            p += 1
            add(0, i, x)
            add(1, i, x)
            spread(c, i, x)
        else:
            while True:  # つながっている一番上へ
                i = before(i)
                if top[i] != i or above[i] == 0 or color[above[i]] != c:
                    break
                i = above[i]
            out.append(down(c, i))
    print("\n".join(map(str, out)))


main()
