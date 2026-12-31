import sys
from bisect import bisect_right
from collections import defaultdict


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    A = data[2:2 + N]
    ban = defaultdict(list)
    for i in range(2 + N, 2 + N + 2 * M, 2):
        ban[data[i]].append(data[i] - data[i + 1])  # 行けない山の大きさ

    shifted = []  # 最大が増えなかった山（小さい順）
    special = {}  # その山のグランディ数
    many = {}  # 2 つ以上の山にある値の個数

    def grundy(x):
        if x in special:
            return special[x]
        return x - bisect_right(shifted, x)

    for x in sorted(ban):
        blocked = {}
        for y in ban[x]:
            g = grundy(y)
            blocked[g] = blocked.get(g, 0) + 1
        best = -1
        for g, c in blocked.items():
            if c == many.get(g, 1) and (best < 0 or g < best):
                best = g
        if best >= 0:
            special[x] = best
            shifted.append(x)
            many[best] = many.get(best, 1) + 1

    total = 0
    for a in A:
        total ^= grundy(a)
    print("Takahashi" if total else "Aoki")


main()
