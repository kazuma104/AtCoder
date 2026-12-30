import sys
from bisect import bisect_left, bisect_right
input = sys.stdin.readline


def main():
    N, Q = map(int, input().split())
    S = input().strip()
    ones = [0] * (N + 1)
    twos = [0] * (N + 1)
    slashes = []
    for i, c in enumerate(S, 1):
        ones[i] = ones[i - 1] + (c == "1")
        twos[i] = twos[i - 1] + (c == "2")
        if c == "/":
            slashes.append(i)
    # a(m) >= b(m) は、ones[m] + twos[m] >= ones[L-1] + twos[R] と同じ
    both = [ones[m] + twos[m] for m in slashes]
    out = []
    for _ in range(Q):
        L, R = map(int, input().split())
        l, r = bisect_left(slashes, L), bisect_right(slashes, R)
        if l == r:
            out.append(0)
            continue
        k = bisect_left(both, ones[L - 1] + twos[R], l, r)
        n = 0
        for i in (k - 1, k):
            if l <= i < r:
                m = slashes[i]
                n = max(n, min(ones[m] - ones[L - 1], twos[R] - twos[m]))
        out.append(2 * n + 1)
    print("\n".join(map(str, out)))


main()
