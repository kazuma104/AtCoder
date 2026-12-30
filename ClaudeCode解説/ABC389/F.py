import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    SIZE = 1 << 19  # 5 * 10^5 より大きい 2 の累乗
    bit = [0] * (SIZE + 1)
    for i in range(1, SIZE + 1):  # 差が全部 1 の BIT
        bit[i] = i & -i

    def find(x):  # 値が x 以上となる最初の場所
        p = 0
        w = SIZE
        while w:
            q = p + w
            if q <= SIZE and bit[q] < x:
                x -= bit[q]
                p = q
            w >>= 1
        return p + 1

    for i in range(1, 2 * N + 1, 2):
        l, r = find(data[i]), find(data[i + 1] + 1)
        while l <= SIZE:
            bit[l] += 1
            l += l & -l
        while r <= SIZE:
            bit[r] -= 1
            r += r & -r
    out = []
    for x in data[2 * N + 2:]:
        s = 0
        while x:
            s += bit[x]
            x &= x - 1
        out.append(s)
    print("\n".join(map(str, out)))


main()
