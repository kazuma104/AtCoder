import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    asks = [[] for _ in range(N + 1)]
    pos = 2 + N
    for i in range(Q):
        asks[data[pos + 3 * i + 1]].append(i)

    base = [0] * 61  # base[k] = 一番上が k ビット目の数
    place = [0] * 61
    ans = [""] * Q
    for p in range(1, N + 1):
        x = data[1 + p]
        where = p
        while x:
            k = x.bit_length()
            if base[k] == 0:
                base[k] = x
                place[k] = where
                break
            if where > place[k]:  # 右の数を基底に残す
                base[k], x = x, base[k]
                place[k], where = where, place[k]
            x ^= base[k]
        for i in asks[p]:
            l = data[pos + 3 * i]
            x = data[pos + 3 * i + 2]
            while x:
                k = x.bit_length()
                if place[k] < l:
                    break
                x ^= base[k]
            ans[i] = "No" if x else "Yes"
    print("\n".join(ans))


main()
