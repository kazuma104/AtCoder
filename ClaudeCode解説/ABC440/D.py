import sys
from bisect import bisect_left, bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = sorted(data[2:2 + N])
    B = [a - i for i, a in enumerate(A)]
    out = []
    for q in range(2 + N, 2 + N + 2 * Q, 2):
        x, y = data[q], data[q + 1]
        s = bisect_left(A, x)
        last = x + y - 1
        out.append(last + bisect_right(B, last - s) - s)
    print("\n".join(map(str, out)))


main()
