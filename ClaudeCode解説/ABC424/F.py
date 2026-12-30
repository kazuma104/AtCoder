import sys
import random


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    bit = [0] * (N + 1)
    out = []
    for i in range(2, 2 + 2 * Q, 2):
        a, b = data[i], data[i + 1]
        x = 0
        j = b
        while j:
            x ^= bit[j]
            j &= j - 1
        j = a
        while j:
            x ^= bit[j]
            j &= j - 1
        if x:
            out.append("No")
            continue
        out.append("Yes")
        h = random.randrange(1, 1 << 60)
        for j in (a, b):
            while j <= N:
                bit[j] ^= h
                j += j & -j
    print("\n".join(out))


main()
