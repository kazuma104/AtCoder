import sys
input = sys.stdin.readline
MOD = 998244353


def series(l, r, odd):  # l 〜 r の中の奇数（偶数）の個数と合計
    if l % 2 != odd:
        l += 1
    if r % 2 != odd:
        r -= 1
    if l > r:
        return 0, 0
    count = (r - l) // 2 + 1
    return count, (l + r) * count // 2


N, M = map(int, input().split())
for _ in range(int(input())):
    a, b, c, d = map(int, input().split())
    ans = 0
    for odd in (0, 1):
        rows, row_sum = series(a, b, odd)
        cols, col_sum = series(c, d, odd)
        ans += M * (row_sum - rows) * cols + rows * col_sum
    print(ans % MOD)
