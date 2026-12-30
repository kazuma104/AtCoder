def main():
    S = input()
    N = len(S)
    MOD = 998244353
    # after[i] = 場所 i 以後の (文字ごとの最初の場所の次)
    after = [{} for _ in range(N + 1)]
    for i in range(N - 1, -1, -1):
        after[i] = dict(after[i + 1])
        after[i][S[i]] = i + 1
    ans = 0
    for k in range(1, N):  # 1 回目は最初の k 文字の中で、ちょうど k 文字目で終わる
        dp = [[0] * (N + 1) for _ in range(k + 1)]
        dp[0][k] = 1
        for i in range(k):
            for j in range(k, N):
                x = dp[i][j]
                if x == 0:
                    continue
                for c, to in after[i].items():
                    if to <= k and c in after[j]:
                        t = after[j][c]
                        dp[to][t] = (dp[to][t] + x) % MOD
        ans += sum(dp[k])
    print(ans % MOD)


main()
