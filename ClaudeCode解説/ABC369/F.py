import sys
from bisect import bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, N = data[:3]
    coins = sorted(zip(data[3::2], data[4::2]))
    tails = []  # 長さごとの、最後の列の最小
    who = []  # そのコインの番号
    before = [-1] * N
    for i, (r, c) in enumerate(coins):
        k = bisect_right(tails, c)
        if k:
            before[i] = who[k - 1]
        if k == len(tails):
            tails.append(c)
            who.append(i)
        else:
            tails[k] = c
            who[k] = i
    route = [(H, W)]
    i = who[-1]
    while i >= 0:
        route.append(coins[i])
        i = before[i]
    route.append((1, 1))
    route.reverse()
    path = []
    for (a, b), (c, d) in zip(route, route[1:]):
        path.append("D" * (c - a) + "R" * (d - b))
    print(len(tails))
    print("".join(path))


main()
