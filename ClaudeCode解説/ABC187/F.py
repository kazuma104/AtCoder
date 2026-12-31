def main():
    N, M = map(int, input().split())
    near = [1 << i for i in range(N)]  # つながっている頂点（自分を含む）
    for _ in range(M):
        a, b = map(int, input().split())
        near[a - 1] |= 1 << (b - 1)
        near[b - 1] |= 1 << (a - 1)

    FULL = 1 << N
    common = [FULL - 1] * FULL  # S の全員とつながっている頂点
    dp = [N] * FULL
    dp[0] = 0
    for s in range(1, FULL):
        low = s & -s  # 番号が一番小さい頂点
        common[s] = common[s ^ low] & near[low.bit_length() - 1]
        if s & common[s] == s:
            dp[s] = 1
            continue
        rest = s ^ low
        best = N
        t = rest  # low と別のグループになる頂点の集合
        while t:
            value = dp[t] + dp[s ^ t]
            if value < best:
                best = value
                if best == 2:
                    break
            t = (t - 1) & rest
        dp[s] = best
    print(dp[FULL - 1])


main()
