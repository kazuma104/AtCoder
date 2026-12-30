import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:]
    follow = [N] * N  # 次に同じ値が出てくる場所
    last = [N] * (N + 2)
    for i in range(N - 1, -1, -1):
        follow[i] = last[A[i]]
        last[A[i]] = i
    begin = [0] * (N + 2)  # 値ごとの範囲
    end = [-1] * (N + 2)
    levels = []
    k = N + 2
    while True:
        k = k // 60 + 1
        levels.append([0] * k)
        if k == 1:
            break

    def flip(i):  # 値 i のしるしを逆にする
        for level in levels:
            i, r = i // 60, i % 60
            old = level[i]
            level[i] = old ^ (1 << r)
            if old != 0 and level[i] != 0:
                return

    def after(i):  # i より大きい、最小のしるし（なければ -1）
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
        return -1

    # l = 0 のときの範囲
    seen = [False] * (N + 2)
    m = 0
    total = 0
    for r in range(N):
        seen[A[r]] = True
        while seen[m]:
            m += 1
        total += m
        if end[m] < 0:
            begin[m] = r
            flip(m)
        end[m] = r
    ans = 0
    for l in range(N):
        ans += total
        # r = l を取り除く（一番小さい値の範囲の先頭にある）
        v = 0 if levels[0][0] & 1 else after(0)
        total -= v
        begin[v] += 1
        if begin[v] > end[v]:
            flip(v)
        a, n = A[l], follow[l]
        low = high = -1
        v = after(a)
        while v >= 0:
            s, e = begin[v], end[v]
            if s >= n:
                break
            if low < 0:
                low = s
            if e >= n:
                high = n - 1
                total -= (v - a) * (n - s)
                begin[v] = n
                break
            high = e
            total -= (v - a) * (e - s + 1)
            flip(v)
            v = after(v)
        if low >= 0:
            if levels[0][a // 60] >> (a % 60) & 1:
                end[a] = high
            else:
                begin[a], end[a] = low, high
                flip(a)
    print(ans)


main()
