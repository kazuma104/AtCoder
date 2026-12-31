import sys
from itertools import accumulate


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = data[2:2 + N]
    total = [0] + list(accumulate(A + A))
    start = 0
    out = []
    p = 2 + N
    for _ in range(Q):
        if data[p] == 1:
            start = (start + data[p + 1]) % N
            p += 2
        else:
            l, r = data[p + 1], data[p + 2]
            p += 3
            out.append(total[start + r] - total[start + l - 1])
    print("\n".join(map(str, out)))


main()
