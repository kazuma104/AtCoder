import sys
from bisect import bisect_left, bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, L, R = data[0], data[1], data[2]
    P = [0]
    for a in data[3:]:
        P.append(P[-1] + a)
    order = sorted(P)
    size = N + 1
    bit = [0] * (size + 1)
    ans = 0
    for p in P:
        i = bisect_right(order, p - L)
        while i:
            ans += bit[i]
            i &= i - 1
        i = bisect_left(order, p - R)
        while i:
            ans -= bit[i]
            i &= i - 1
        i = bisect_left(order, p) + 1
        while i <= size:
            bit[i] += 1
            i += i & -i
    print(ans)


main()
