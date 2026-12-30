import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, C, M = data[:3]
    INF = 1 << 60
    left = [-INF] * (N + 1)  # dp[j] + C j の、1 〜 j の最大
    right = [-INF] * (N + 1)  # dp[j] - C j の、j 〜 N の最大（逆順に入れる）

    def update(t, x):
        i, y = t, x + C * t
        while i <= N:
            if left[i] < y:
                left[i] = y
            i += i & -i
        i, y = N + 1 - t, x - C * t
        while i <= N:
            if right[i] < y:
                right[i] = y
            i += i & -i

    update(1, 0)
    best = 0
    for q in range(3, 3 + 2 * M, 2):
        t, p = data[q], data[q + 1]
        a = b = -INF
        i = t
        while i:
            if left[i] > a:
                a = left[i]
            i &= i - 1
        i = N + 1 - t
        while i:
            if right[i] > b:
                b = right[i]
            i &= i - 1
        x = max(a - C * t, b + C * t) + p
        if x > best:
            best = x
        update(t, x)
    print(best)


main()
