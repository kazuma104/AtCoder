import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    D = data[1]
    size = 1
    while size < 500002:
        size *= 2
    tree = [0] * (2 * size)
    for a in data[2:]:
        l = max(0, a - D) + size
        r = min(500001, a + D) + 1 + size
        best = 0
        while l < r:
            if l & 1:
                if tree[l] > best:
                    best = tree[l]
                l += 1
            if r & 1:
                r -= 1
                if tree[r] > best:
                    best = tree[r]
            l >>= 1
            r >>= 1
        best += 1
        i = a + size
        while i and tree[i] < best:
            tree[i] = best
            i >>= 1
    print(tree[1])


main()
