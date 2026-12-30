import sys
from itertools import accumulate


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    p = 1
    for _ in range(data[0]):
        N, W = data[p], data[p + 1]
        s = [0] * (2 * W)
        for i in range(N):
            s[i % (2 * W)] += data[p + 2 + i]
        p += 2 + N
        total = [0] + list(accumulate(s + s))
        print(min([total[k + W] - total[k] for k in range(2 * W)]))


main()
