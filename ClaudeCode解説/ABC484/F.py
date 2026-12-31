import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    size = 1 << N.bit_length()
    tree = [-1] * (2 * size)
    tree[size:size + N] = data[2:2 + N]
    for v in range(size - 1, 0, -1):
        a, b = tree[2 * v], tree[2 * v + 1]
        tree[v] = b if a == -1 else a if b == -1 or a == b else 0
    out = []
    for q in range(2 + N, 2 + N + 3 * Q, 3):
        t, l, r = data[q], data[q + 1], data[q + 2]
        if t == 1:
            v = l - 1 + size
            tree[v] = r
            v >>= 1
            while v:
                a, b = tree[2 * v], tree[2 * v + 1]
                tree[v] = b if a == -1 else a if b == -1 or a == b else 0
                v >>= 1
        else:
            l += size - 1
            r += size
            x = -1
            while l < r:
                if l & 1:
                    b = tree[l]
                    x = b if x == -1 else x if b == -1 or x == b else 0
                    l += 1
                if r & 1:
                    r -= 1
                    b = tree[r]
                    x = b if x == -1 else x if b == -1 or x == b else 0
                l >>= 1
                r >>= 1
            out.append("Yes" if x else "No")
    print("\n".join(out))


main()
