import sys


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    size = 2 * K + 1
    dp = [-(1 << 60)] * size
    dp[0] = 0
    for i in range(2, 2 + 2 * N, 2):
        a, b = data[i], data[i + 1]
        for j in range(size - 1, 0, -1):
            x, y = dp[j], dp[j - 1]
            dp[j] = (x if x > y else y) + (b if j & 1 else a)
        dp[0] += a
    print(max(dp))


main()
