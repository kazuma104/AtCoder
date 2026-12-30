import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    out = []
    for i in range(1, len(data), 4):
        a, b, c, d = data[i], data[i + 1], data[i + 2], data[i + 3]
        ks = []
        while True:
            # a/b < p/q < c/d を探す（b = 0 は起こらない。d = 0 は無限大）
            k = a // b
            if d == 0 or k + 1 <= (c - 1) // d:  # 整数 k + 1 が中にある
                p, q = k + 1, 1
                break
            ks.append(k)
            a, b, c, d = d, c - k * d, b, a - k * b
        while ks:
            p, q = q, p  # 逆数にもどす
            p += ks.pop() * q
        out.append(q)
    print("\n".join(map(str, out)))


main()
