import sys
from itertools import accumulate


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    s = [0] + list(accumulate(data[2:2 + N]))
    out = []
    p = 2 + N
    for _ in range(Q):
        if data[p] == 1:
            x = data[p + 1]
            s[x] = s[x - 1] + s[x + 1] - s[x]
            p += 2
        else:
            out.append(s[data[p + 2]] - s[data[p + 1] - 1])
            p += 3
    print("\n".join(map(str, out)))


main()
