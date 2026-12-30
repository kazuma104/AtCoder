import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    base = data[2:2 + N]  # 範囲に足す分をのぞいた値
    bit = [0] * (N + 2)
    every = 0  # 全部の箱に足す分

    def add(i, x):
        i += 1
        while i <= N:
            bit[i] += x
            i += i & -i

    def value(i):
        s = base[i] + every
        i += 1
        while i:
            s += bit[i]
            i &= i - 1
        return s

    for b in data[2 + N:]:
        k = value(b)
        base[b] -= k  # 0 にする
        every += k // N
        rest = k % N
        l = b + 1
        r = b + 1 + rest  # [l, r) に 1 ずつ
        if r <= N:
            add(l, 1)
            add(r, -1)
        else:
            add(l, 1)
            add(0, 1)
            add(r - N, -1)
    print(*[value(i) for i in range(N)])


main()
