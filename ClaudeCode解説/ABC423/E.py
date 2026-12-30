import sys
from itertools import accumulate


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    A = [0] + data[2:2 + N]
    s0 = list(accumulate(A))
    s1 = list(accumulate([j * a for j, a in enumerate(A)]))
    s2 = list(accumulate([j * j * a for j, a in enumerate(A)]))
    out = []
    for i in range(2 + N, 2 + N + 2 * Q, 2):
        l, r = data[i], data[i + 1]
        x = s0[r] - s0[l - 1]
        y = s1[r] - s1[l - 1]
        z = s2[r] - s2[l - 1]
        out.append(-z + (l + r) * y - (l - 1) * (r + 1) * x)
    print("\n".join(map(str, out)))


main()
