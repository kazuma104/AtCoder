import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    H, W = data[0], data[1]
    MOD = 10**9 + 7
    width = W + 2
    # 周りを、大きい数(dp は 0)で囲む
    BIG = 10**9 + 1
    a = [BIG] * (width * (H + 2))
    cells = []
    for i in range(H):
        begin = (i + 1) * width + 1
        a[begin:begin + W] = data[2 + i * W:2 + (i + 1) * W]
        cells.extend(range(begin, begin + W))

    cells.sort(key=a.__getitem__, reverse=True)  # 数の大きい順
    dp = [0] * len(a)
    total = 0
    for v in cells:
        x = a[v]
        ways = 1
        if a[v - 1] > x:
            ways += dp[v - 1]
        if a[v + 1] > x:
            ways += dp[v + 1]
        if a[v - width] > x:
            ways += dp[v - width]
        if a[v + width] > x:
            ways += dp[v + width]
        ways %= MOD
        dp[v] = ways
        total += ways
    print(total % MOD)


main()
