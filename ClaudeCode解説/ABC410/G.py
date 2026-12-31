import sys
from bisect import bisect_left


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    n = 2 * N
    right = [0] * (4 * N + 1)  # 左はし -> 右はし
    for a, b in zip(data[1::2], data[2::2]):
        if a > b:
            a, b = b, a
        right[a] = b
        right[b] = a + n
        right[a + n] = b + n
    best = []
    for r in right:
        if r:
            k = bisect_left(best, -r)
            if k == len(best):
                best.append(-r)
            else:
                best[k] = -r
    print(len(best))


main()
