import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W, N = data[:3]
    size = 1
    while size < W:
        size *= 2
    low = [H + 1] * (2 * size)  # 区間の最小
    mark = [H + 1] * (2 * size)  # 区間全体への「この値以下にする」印
    order = sorted(range(N), key=lambda i: -data[3 + 3 * i])
    ans = [0] * N
    for i in order:
        c, length = data[4 + 3 * i] - 1, data[5 + 3 * i]
        l, r = c + size, c + length + size
        x = H + 1
        # 上にある印も見る
        for v in (l, r - 1):
            while v:
                if mark[v] < x:
                    # この印の区間は、必ずバーの範囲と重なる
                    x = mark[v]
                v >>= 1
        a, b = l, r
        while a < b:
            if a & 1:
                if low[a] < x:
                    x = low[a]
                a += 1
            if b & 1:
                b -= 1
                if low[b] < x:
                    x = low[b]
            a >>= 1
            b >>= 1
        x -= 1
        ans[i] = x
        a, b = l, r
        while a < b:
            if a & 1:
                low[a] = mark[a] = x
                a += 1
            if b & 1:
                b -= 1
                low[b] = mark[b] = x
            a >>= 1
            b >>= 1
        for v in (l >> 1, r - 1 >> 1):
            while v:
                y = low[2 * v] if low[2 * v] < low[2 * v + 1] else low[2 * v + 1]
                if y < low[v]:
                    low[v] = y
                v >>= 1
    print("\n".join(map(str, ans)))


main()
