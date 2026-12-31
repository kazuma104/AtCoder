import sys
from bisect import bisect_left


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    points = sorted((t + x, t - x) for t, x in zip(data[1::2], data[2::2]))
    last = []
    for u, v in points:
        i = bisect_left(last, -v)
        if i == len(last):
            last.append(-v)
        else:
            last[i] = -v
    print(len(last))


main()
