import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    D = data[2:2 + N]
    P = data[2 + N:2 + 2 * N]
    changes = data[2 + 2 * N:]
    D += changes[1::3]
    P += changes[2::3]
    total = N + Q
    # 締め切りの順の番号
    order = sorted(range(total), key=D.__getitem__)
    place = [0] * total
    for i, v in enumerate(order):
        place[v] = i
    last = [0] * (N + 2)  # 締め切り d 以下の仕事の個数
    for d in D:
        last[d] += 1
    for d in range(1, N + 2):
        last[d] += last[d - 1]
    INF = 1 << 60
    size = 1
    while size < total:
        size *= 2
    chosen = [INF] * (2 * size)  # 選んだ仕事の報酬の最小
    unused = [0] * (2 * size)  # 選んでいない仕事の報酬の最大
    days = 1
    while days <= N:
        days *= 2
    add = [0] * (2 * days)
    low = [0] * (2 * days)
    for t in range(days):
        add[days + t] = 1 if t > 0 else INF  # 0 日目は使わない（あとで引く）
        low[days + t] = add[days + t]
    add[days] = 0
    low[days] = INF
    for v in range(days - 1, 0, -1):
        add[v] = add[2 * v] + add[2 * v + 1]
        low[v] = min(low[2 * v], add[2 * v] + low[2 * v + 1])

    def change_day(d, x):  # 締め切り d の選んだ仕事が x 個減る
        v = days + d
        add[v] += x
        low[v] += x
        v >>= 1
        while v:
            a = low[2 * v]
            b = add[2 * v] + low[2 * v + 1]
            low[v] = a if a < b else b
            add[v] = add[2 * v] + add[2 * v + 1]
            v >>= 1

    def set_chosen(i, x):
        v = size + i
        chosen[v] = x
        v >>= 1
        while v:
            a, b = chosen[2 * v], chosen[2 * v + 1]
            chosen[v] = a if a < b else b
            v >>= 1

    def set_unused(i, x):
        v = size + i
        unused[v] = x
        v >>= 1
        while v:
            a, b = unused[2 * v], unused[2 * v + 1]
            unused[v] = a if a > b else b
            v >>= 1

    def select(v):  # 仕事 v を選んでいる方へ
        set_unused(place[v], 0)
        set_chosen(place[v], P[v])
        change_day(D[v], -1)

    def release(v):  # 仕事 v を選んでいない方へ
        set_chosen(place[v], INF)
        set_unused(place[v], P[v])
        change_day(D[v], 1)

    reward = 0

    def insert(job):
        nonlocal reward
        select(job)
        reward += P[job]
        if low[1] >= 0:
            return
        v, s = 1, 0  # 余裕がマイナスの、一番早い日
        while v < days:
            v *= 2
            if s + low[v] >= 0:
                s += add[v]
                v += 1
        t = v - days
        # 締め切り t 以下の、選んだ仕事の最小
        l, r = size, size + last[t]
        best, where = INF, 0
        while l < r:
            if l & 1:
                if chosen[l] < best:
                    best, where = chosen[l], l
                l += 1
            if r & 1:
                r -= 1
                if chosen[r] < best:
                    best, where = chosen[r], r
            l >>= 1
            r >>= 1
        while where < size:
            where *= 2
            if chosen[where] != best:
                where += 1
        release(order[where - size])
        reward -= best

    def erase(job):
        nonlocal reward
        if chosen[size + place[job]] == INF:
            set_unused(place[job], 0)
            return
        release(job)
        set_unused(place[job], 0)
        reward -= P[job]
        t = 0  # 余裕が 0 の、一番遅い日
        if low[1] == 0:
            v, s = 1, 0
            while v < days:
                v *= 2
                if s + add[v] + low[v + 1] == 0:
                    s += add[v]
                    v += 1
            t = v - days
        l, r = size + last[t], 2 * size
        best, where = 0, 0
        while l < r:
            if l & 1:
                if unused[l] > best:
                    best, where = unused[l], l
                l += 1
            if r & 1:
                r -= 1
                if unused[r] > best:
                    best, where = unused[r], r
            l >>= 1
            r >>= 1
        if best == 0:
            return
        while where < size:
            where *= 2
            if unused[where] != best:
                where += 1
        select(order[where - size])
        reward += best

    for job in range(N):
        insert(job)
    now = list(range(N))
    out = []
    for q in range(Q):
        c = changes[3 * q] - 1
        erase(now[c])
        now[c] = N + q
        insert(N + q)
        out.append(reward)
    print("\n".join(map(str, out)))


main()
