import sys
from bisect import bisect_left


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    W = [0] + data[1:1 + N]
    # スタック：かたまりの一番大きい番号、右にそろっているか、そろった場所
    last, right, place = [N], [False], [0]

    def interval(k, v):  # かたまり k にある区間 v の、左はしと右はし
        if right[k]:
            return place[k] - W[v], place[k]
        return place[k], place[k] + W[v]

    out = []
    for i in range(2 + N, 2 + N + 2 * data[1 + N], 2):
        kind, v = data[i], data[i + 1]
        if kind < 3:
            # v を含むかたまりは、last が v 以上の、一番上のもの
            while last[-1] < v:
                last.pop()
                right.pop()
                place.pop()
            l, r = interval(len(last) - 1, v)
            if last[-1] == v:
                last.pop()
                right.pop()
                place.pop()
            last.append(v)
            right.append(kind == 2)
            place.append(r if kind == 2 else l)
        else:
            x = v
            low, high = -1, len(last)  # low までは含む、high からは含まない
            while high - low > 1:
                m = (low + high) // 2
                l, r = interval(m, last[m])
                if l <= x < r:
                    low = m
                else:
                    high = m
            if low < 0:
                out.append(0)
                continue
            need = place[low] - x if right[low] else x - place[low] + 1
            smallest = last[low + 1] + 1 if low + 1 < len(last) else 1
            k = bisect_left(W, need, smallest, last[low] + 1)
            out.append(N - k + 1)
    print("\n".join(map(str, out)))


main()
