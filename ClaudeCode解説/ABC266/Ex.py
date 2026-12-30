import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    points = []
    for i in range(1, len(data), 4):
        t, x, y, a = data[i:i + 4]
        u, v = t - x - y, t + x - y
        if u >= 0 and v >= 0:  # 最初の場所から行ける
            points.append((y, u, v, a))
    points.sort()
    n = len(points)
    if n == 0:
        print(0)
        return
    U = [p[1] for p in points]
    values = {v: i + 1 for i, v in enumerate(sorted({p[2] for p in points}))}
    V = [values[p[2]] for p in points]
    A = [p[3] for p in points]
    size = len(values)
    best = [0] * n  # ここの前までの最大
    bit = [0] * (size + 1)

    def solve(l, r, order):  # order = l 〜 r-1 を U の小さい順に並べたもの
        if r - l == 1:
            return
        m = (l + r) // 2
        left = [i for i in order if i < m]
        right = [i for i in order if i >= m]
        solve(l, m, left)
        k = 0
        for j in right:
            while k < len(left) and U[left[k]] <= U[j]:
                i = left[k]
                x = best[i] + A[i]
                p = V[i]
                while p <= size and bit[p] < x:
                    bit[p] = x
                    p += p & -p
                k += 1
            p = V[j]
            x = best[j]
            while p > 0:
                if bit[p] > x:
                    x = bit[p]
                p &= p - 1
            best[j] = x
        for i in left[:k]:  # BIT を元にもどす
            p = V[i]
            while p <= size and bit[p]:
                bit[p] = 0
                p += p & -p
        solve(m, r, right)

    solve(0, n, sorted(range(n), key=lambda i: U[i]))
    print(max(b + a for b, a in zip(best, A)))


main()
