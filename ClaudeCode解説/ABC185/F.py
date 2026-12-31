import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, Q = data[0], data[1]
    tree = [0] + data[2:2 + N]
    for i in range(1, N + 1):  # 親に渡す
        p = i + (i & -i)
        if p <= N:
            tree[p] ^= tree[i]

    out = []
    pos = 2 + N
    for _ in range(Q):
        t, x, y = data[pos], data[pos + 1], data[pos + 2]
        pos += 3
        if t == 1:
            while x <= N:
                tree[x] ^= y
                x += x & -x
        else:
            result = 0
            while y > 0:
                result ^= tree[y]
                y -= y & -y
            x -= 1
            while x > 0:
                result ^= tree[x]
                x -= x & -x
            out.append(result)
    print("\n".join(map(str, out)))


main()
