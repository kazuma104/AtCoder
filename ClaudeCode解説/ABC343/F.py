import sys


def merge(p, q):  # (1 番の値, 個数, 2 番の値, 個数)
    a, ca, b, cb = p
    c, cc, d, cd = q
    if a == c:
        if b == d:
            return (a, ca + cc, b, cb + cd)
        return (a, ca + cc, b, cb) if b > d else (a, ca + cc, d, cd)
    if a < c:
        a, ca, b, cb, c, cc = c, cc, d, cd, a, ca
    # a が一番大きい。2 番目は b か c
    if b == c:
        return (a, ca, b, cb + cc)
    return (a, ca, b, cb) if b > c else (a, ca, c, cc)


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    size = 1
    while size < N:
        size *= 2
    empty = (-1, 0, -1, 0)
    tree = [empty] * (2 * size)
    for i in range(N):
        tree[size + i] = (data[2 + i], 1, -1, 0)
    for i in range(size - 1, 0, -1):
        tree[i] = merge(tree[2 * i], tree[2 * i + 1])
    out = []
    for q in range(2 + N, 2 + N + 3 * Q, 3):
        t, l, r = data[q:q + 3]
        if t == 1:
            i = l - 1 + size
            tree[i] = (r, 1, -1, 0)
            i >>= 1
            while i:
                tree[i] = merge(tree[2 * i], tree[2 * i + 1])
                i >>= 1
        else:
            l += size - 1
            r += size
            result = empty
            while l < r:
                if l & 1:
                    result = merge(result, tree[l])
                    l += 1
                if r & 1:
                    r -= 1
                    result = merge(result, tree[r])
                l >>= 1
                r >>= 1
            out.append(result[3])
    print("\n".join(map(str, out)))


main()
