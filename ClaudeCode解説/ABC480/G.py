import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N = data[0]
    A = data[1:]
    BIG = 1 << 50
    size = 1 << N.bit_length()
    low = [2 * BIG] * (2 * size)  # 部分の最小（自分に足した数も入れる）
    plus = [0] * size

    def point(i, x):  # 場所 i に x を足す
        v = i + size
        low[v] += x
        v >>= 1
        while v:
            a, b = low[2 * v], low[2 * v + 1]
            low[v] = (a if a < b else b) + plus[v]
            v >>= 1

    def add(l, r, x):  # l 〜 r - 1 に x を足す
        if r - l == 1:
            point(l, x)
            return
        l += size
        r += size
        a, b = l, r - 1
        while l < r:
            if l & 1:
                low[l] += x
                if l < size:
                    plus[l] += x
                l += 1
            if r & 1:
                r -= 1
                low[r] += x
                if r < size:
                    plus[r] += x
            l >>= 1
            r >>= 1
        a >>= 1
        b >>= 1
        while a:
            x, y = low[2 * a], low[2 * a + 1]
            low[a] = (x if x < y else y) + plus[a]
            if a != b:
                x, y = low[2 * b], low[2 * b + 1]
                low[b] = (x if x < y else y) + plus[b]
            a >>= 1
            b >>= 1

    dp = 0  # dp[i]
    # 範囲の始まりと値のスタック（最大は下から大きい順、最小は小さい順）
    big_at, big = [], []
    small_at, small = [], []
    for i in range(N):  # A[i] を加え、dp[i + 1] を求める
        x = A[i]
        point(i, dp - BIG)  # j = i を入れる（まだ使えない）
        if i > 0:
            point(i - 1, -BIG)  # j = i - 1 を使えるようにする
        end = i
        while big and big[-1] <= x:
            s, y = big_at.pop(), big.pop()
            if x > y:
                add(s, end, x - y)
            end = s
        big_at.append(end)
        big.append(x)
        end = i
        while small and small[-1] >= x:
            s, y = small_at.pop(), small.pop()
            if x < y:
                add(s, end, y - x)
            end = s
        small_at.append(end)
        small.append(x)
        dp = low[1]
        if dp > BIG // 2:
            dp = BIG
    print(dp)


main()
