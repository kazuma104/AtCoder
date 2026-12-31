import sys
from math import isqrt


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    L = 10**6
    kinds = [0] * (L + 1)
    for p in range(2, L + 1):
        if kinds[p] == 0:  # p は素数
            for m in range(p, L + 1, p):
                kinds[m] += 1
    best = [0] * (L + 1)
    for m in range(1, L + 1):
        best[m] = m if kinds[m] == 2 else best[m - 1]
    print("\n".join([str(best[isqrt(a)] ** 2) for a in data[1:]]))


main()
