import sys
from bisect import bisect_right


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    H, L = data[1:2 * N + 1:2], data[2:2 * N + 1:2]
    for i in range(N - 2, -1, -1):
        H[i] = max(H[i], H[i + 1])
    print("\n".join([str(H[bisect_right(L, t)]) for t in data[2 * N + 2:]]))


main()
