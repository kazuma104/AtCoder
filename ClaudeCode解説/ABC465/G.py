import sys


def floor_sum(n, m, a, b):  # Σ_{k=0}^{n-1} floor((a k + b) / m)（a, b は 0 以上）
    ans = 0
    while True:
        ans += n * (n - 1) // 2 * (a // m) + n * (b // m)
        a %= m
        b %= m
        top = a * n + b
        if top < m:
            return ans
        n, b = top // m, top % m
        a, m = m, a


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M, C, K = data[:4]
    A = data[4:4 + N]
    Q = data[4 + N]
    queries = data[5 + N:]
    values = sorted(set(A) | set(queries[1::2]))
    n = len(values)
    index = {x: i for i, x in enumerate(values)}
    round_trip = values[0] == 0 and values[-1] == M - 1  # 輪がつながるか
    # 値が続いている部分の、はしの番号
    head = list(range(n))
    tail = list(range(n))
    for i in range(1, n):
        if values[i] == values[i - 1] + 1:
            head[i] = head[i - 1]
    for i in range(n - 2, -1, -1):
        if values[i] + 1 == values[i + 1]:
            tail[i] = tail[i + 1]

    # A にない値のしるし（番号 i は、場所 i + 1 に置く）
    levels = []
    k = n + 2
    while True:
        k = k // 60 + 1
        levels.append([0] * k)
        if k == 1:
            break

    def flip(i):
        for level in levels:
            i, r = i // 60, i % 60
            old = level[i]
            level[i] = old ^ (1 << r)
            if old != 0 and level[i] != 0:
                return

    def before(i):  # i より前の最後のしるし
        for h in range(len(levels)):
            i, r = i // 60, i % 60
            x = levels[h][i] & ((1 << r) - 1)
            if x:
                i = i * 60 + x.bit_length() - 1
                while h:
                    h -= 1
                    i = i * 60 + levels[h][i].bit_length() - 1
                return i

    def after(i):  # i より後の最初のしるし
        for h in range(len(levels)):
            i, r = i // 60, i % 60
            x = levels[h][i] >> r >> 1
            if x:
                i = i * 60 + r + (x & -x).bit_length()
                while h:
                    h -= 1
                    x = levels[h][i]
                    i = i * 60 + (x & -x).bit_length() - 1
                return i

    for i in range(n + 2):  # 0 と n + 1 は、はしのしるし
        flip(i)

    u = (M - C) % M

    def change(i):  # 番号 i の値がない状態での、入れたときの増え方
        b = min(after(i + 1) - 2, tail[i])
        r = b - i
        if b == n - 1 and round_trip:
            r += min(after(0) - 2, tail[0]) + 1
        a = max(before(i + 1), head[i])
        l = i - a
        if a == 0 and round_trip:
            l += n - max(before(n + 1), head[n - 1])
        # v_k - (x - l) が、輪の上で l + 1 より小さい k の個数
        w = (l - values[i]) % M + M
        c = floor_sum(K, M, u, w) - floor_sum(K, M, u, w - l - 1)
        return (r + 1) * c

    count = [0] * n
    kinds = 0
    total = 0

    def add(i):
        nonlocal kinds, total
        count[i] += 1
        if count[i] == 1:
            kinds += 1
            if kinds < M:
                total += change(i)
            flip(i + 1)

    def remove(i):
        nonlocal kinds, total
        count[i] -= 1
        if count[i] == 0:
            flip(i + 1)
            if kinds == M:
                x = values[i]
                total = C * (K * (K - 1) // 2) + x * K - M * floor_sum(K, M, C, x)
            else:
                total -= change(i)
            kinds -= 1

    for x in A:
        add(index[x])
    out = []
    for q in range(0, 2 * Q, 2):
        i, x = queries[q] - 1, queries[q + 1]
        remove(index[A[i]])
        A[i] = x
        add(index[x])
        out.append(K * M if kinds == M else total)
    print("\n".join(map(str, out)))


main()
