import sys


def main():
    N = int(sys.stdin.readline())
    A = list(map(int, sys.stdin.readline().split()))
    size = 1
    while size < N:
        size *= 2
    cover = [0] * (2 * size)
    length = [0] * (2 * size)
    full = [1] * (2 * size)
    for i in range(size - 1, 0, -1):
        full[i] = 2 * full[2 * i]

    def add(l, r, x):  # R の範囲 [l, r)
        l += size
        r += size
        a, b = l, r - 1
        while l < r:
            if l & 1:
                cover[l] += x
                fix(l)
                l += 1
            if r & 1:
                r -= 1
                cover[r] += x
                fix(r)
            l >>= 1
            r >>= 1
        a >>= 1
        b >>= 1
        while a:
            fix(a)
            if a != b:
                fix(b)
            a >>= 1
            b >>= 1

    def fix(v):
        if cover[v]:
            length[v] = full[v]
        elif v < size:
            length[v] = length[2 * v] + length[2 * v + 1]
        else:
            length[v] = 0

    before = [-1] * N  # 前に同じ数が出てきた場所
    after = [N] * N  # 次に同じ数が出てくる場所
    last = {}
    for i, a in enumerate(A):
        if a in last:
            before[i] = last[a]
            after[last[a]] = i
        last[a] = i
    start = [[] for _ in range(N + 1)]
    for i in range(N):
        start[before[i] + 1].append(i)
    ans = 0
    for L in range(N):
        for i in start[L]:
            add(i, after[i], 1)
        ans += length[1]
        add(L, after[L], -1)  # 要素 L の長方形は L = L まで
    print(ans)


main()
