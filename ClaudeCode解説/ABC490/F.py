import sys
from math import gcd


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, K = data[0], data[1]
    D = [(b - a) % 8 for a, b in zip(data[2:2 + N], data[2 + N:])]
    g = gcd(N, K)
    x = [0] * N  # 輪の最初の値を 0 としたときの値
    INF = 1 << 60
    dp = [INF] * 8  # c の合計の余りごとの、コストの最小
    dp[0] = 0
    for s in range(g):
        count = [0] * 8  # 輪の中の値の個数
        i = s
        value = 0
        while True:
            x[i] = value
            count[value] += 1
            i += K
            if i >= N:
                i -= N
            value = (value + D[i] - D[i - 1]) % 8
            if i == s:
                break
        if value != 0:
            print(-1)
            return
        new = [INF] * 8
        for c in range(8):
            cost = 0
            for v in range(8):
                cost += count[v] * ((v + c) & 7)
            for r in range(8):
                y = dp[r] + cost
                if y < new[(r + c) & 7]:
                    new[(r + c) & 7] = y
        dp = new
    # ライト K - 1 の式：x[0] + ... + x[K-1] = D[K-1]
    base = sum(x[:K])
    ans = INF
    for r in range(8):
        if (base + K // g * r - D[K - 1]) % 8 == 0:
            ans = min(ans, dp[r])
    print(ans if ans < INF else -1)


main()
