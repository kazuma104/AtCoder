import sys
from bisect import bisect_left
from itertools import accumulate


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = sorted(data[2:2 + N])
    total = [0] + list(accumulate(A))
    out = []
    for b in data[2 + N:]:
        if A[-1] < b:
            out.append(-1)
        else:
            k = bisect_left(A, b)
            out.append(total[k] + (N - k) * (b - 1) + 1)
    print("\n".join(map(str, out)))


main()
