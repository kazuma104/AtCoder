def main():
    N, K = map(int, input().split())
    P = [0] + list(map(int, input().split())) + [0]
    S = [0] * (N + 2)  # P の累積和
    T = [0] * (N + 2)  # y P_y の累積和
    for y in range(1, N + 2):
        S[y] = S[y - 1] + P[y]
        T[y] = T[y - 1] + y * P[y]

    def cost(l, r):  # l と r の間（0 と N+1 は番兵）
        if l == 0:
            if r == N + 1:
                return 1 << 60
            return r * S[r] - T[r]  # 全部 r へ
        if r == N + 1:
            return (T[N] - T[l]) - l * (S[N] - S[l])  # 全部 l へ
        m = (l + r) // 2
        return (T[m] - T[l]) - l * (S[m] - S[l]) + r * (S[r] - S[m]) - (T[r] - T[m])

    dp = [0] * (N + 2)
    count = [0] * (N + 2)

    def solve(fee):  # (最小の費用, そのときの一番少ない個数)
        # (l, l が一番よい範囲の始まり)
        ls = [0]
        starts = [1]
        head = 0
        for r in range(1, N + 2):
            while head + 1 < len(ls) and starts[head + 1] <= r:
                head += 1
            l = ls[head]
            dp[r] = dp[l] + cost(l, r) + fee
            count[r] = count[l] + 1
            if r == N + 1:
                break
            # r を候補に加える
            while len(ls) > head:
                l = ls[-1]
                s = max(starts[-1], r + 1)
                a, b = dp[r] + cost(r, s), dp[l] + cost(l, s)
                if a < b or (a == b and count[r] < count[l]):
                    ls.pop()
                    starts.pop()
                else:
                    break
            if len(ls) <= head:
                ls.append(r)
                starts.append(r + 1)
            else:
                l = ls[-1]
                ok, ng = N + 2, max(starts[-1], r + 1)  # ok からは r の方がよい
                while ok - ng > 1:
                    s = (ok + ng) // 2
                    a, b = dp[r] + cost(r, s), dp[l] + cost(l, s)
                    if a < b or (a == b and count[r] < count[l]):
                        ok = s
                    else:
                        ng = s
                if ok <= N + 1:
                    ls.append(r)
                    starts.append(ok)
        # 番兵 N+1 の分の料金は除く
        return dp[N + 1] - fee, count[N + 1] - 1

    low, high = -1, N * 10**5 + 1  # high なら K 個以下
    while high - low > 1:
        fee = (low + high) // 2
        if solve(fee)[1] <= K:
            high = fee
        else:
            low = fee
    value, _ = solve(high)
    print(value - high * K)


main()
