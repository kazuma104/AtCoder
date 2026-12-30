import sys
input = sys.stdin.readline


def main():
    N, K = map(int, input().split())
    segments = [tuple(map(int, input().split())) for _ in range(K)]
    MOD = 998244353

    # dp[i]  = マス i に着く方法の数
    # acc[i] = dp[1] + dp[2] + ... + dp[i]
    dp = [0] * (N + 1)
    acc = [0] * (N + 1)
    dp[1] = acc[1] = 1

    for i in range(2, N + 1):
        ways = 0
        for L, R in segments:
            # L~R マス進んで i に着く → 直前にいたのはマス i-R ~ i-L
            right = i - L
            left = max(1, i - R)
            if right >= left:
                ways += acc[right] - acc[left - 1]
        dp[i] = ways % MOD
        acc[i] = (acc[i - 1] + dp[i]) % MOD

    print(dp[N])


if __name__ == "__main__":
    main()
