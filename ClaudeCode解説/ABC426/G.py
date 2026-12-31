import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    W, V = data[1:1 + 2 * N:2], data[2:1 + 2 * N:2]
    Q = data[1 + 2 * N]
    p = 2 + 2 * N
    X = 501
    table = [0] * (N * X)
    ans = [0] * Q

    def extend(old, new, i):  # 表 old にアイテム i を加えて、表 new を作る（old < 0 は空の表）
        w, v = W[i], V[i]
        if old < 0:
            for c in range(new, new + w):
                table[c] = 0
            for c in range(new + w, new + X):
                table[c] = v
            return
        d = new - old
        for c in range(old, old + w):
            table[c + d] = table[c]
        for c in range(old + w, old + X):
            a, b = table[c], table[c - w] + v
            table[c + d] = a if a > b else b

    stack = [(0, N, list(range(Q)))]
    while stack:
        a, b, queries = stack.pop()
        if not queries:
            continue
        if b - a == 1:
            for q in queries:
                if data[p + 3 * q + 2] >= W[a]:
                    ans[q] = V[a]
            continue
        m = (a + b) // 2
        small, big, cross = [], [], []
        for q in queries:
            l, r = data[p + 3 * q] - 1, data[p + 3 * q + 1]
            if r <= m:
                small.append(q)
            elif l >= m:
                big.append(q)
            else:
                cross.append(q)
        stack.append((a, m, small))
        stack.append((m, b, big))
        if not cross:
            continue
        extend(-1, (m - 1) * X, m - 1)
        for i in range(m - 2, a - 1, -1):
            extend((i + 1) * X, i * X, i)
        extend(-1, m * X, m)
        for i in range(m + 1, b):
            extend((i - 1) * X, i * X, i)
        for q in cross:
            C = data[p + 3 * q + 2]
            x = (data[p + 3 * q] - 1) * X
            y = (data[p + 3 * q + 1] - 1) * X + C
            best = 0
            for c in range(C + 1):
                s = table[x + c] + table[y - c]
                if s > best:
                    best = s
            ans[q] = best
    print("\n".join(map(str, ans)))


main()
