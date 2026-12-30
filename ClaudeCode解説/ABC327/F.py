import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, D, W = data[:3]
    apples = sorted(zip(data[3::2], data[4::2]))
    size = 1
    while size < 200001:
        size *= 2
    extra = [0] * (2 * size)  # その区間全体に足した数
    best = [0] * (2 * size)  # 区間の中の最大（自分に足した分を含む）

    def add(l, r, x):  # [l, r)
        l += size
        r += size
        a, b = l, r - 1
        while l < r:
            if l & 1:
                extra[l] += x
                best[l] += x
                l += 1
            if r & 1:
                r -= 1
                extra[r] += x
                best[r] += x
            l >>= 1
            r >>= 1
        a >>= 1
        b >>= 1
        while a:
            p, q = best[2 * a], best[2 * a + 1]
            best[a] = (p if p > q else q) + extra[a]
            if a != b:
                p, q = best[2 * b], best[2 * b + 1]
                best[b] = (p if p > q else q) + extra[b]
            a >>= 1
            b >>= 1

    ans = 0
    old = 0
    for i, (t, x) in enumerate(apples):
        while apples[old][0] <= t - D:
            y = apples[old][1]
            add(max(1, y - W + 1), y + 1, -1)
            old += 1
        add(max(1, x - W + 1), x + 1, 1)
        if best[1] > ans:
            ans = best[1]
    print(ans)


main()
