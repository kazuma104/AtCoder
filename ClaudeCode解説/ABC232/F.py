def main():
    N, X, Y = map(int, input().split())
    A = list(map(int, input().split()))
    B = list(map(int, input().split()))
    INF = 10**30
    dp = [INF] * (1 << N)
    dp[0] = 0
    for s in range((1 << N) - 1):
        now = dp[s]
        b = B[bin(s).count("1")]  # 次の場所に来るべき数
        skipped = 0  # i より前にあって、まだ置いていない数
        for i in range(N):
            if not s >> i & 1:
                cost = now + abs(A[i] - b) * X + skipped * Y
                if cost < dp[s | 1 << i]:
                    dp[s | 1 << i] = cost
                skipped += 1
    print(dp[-1])


main()
