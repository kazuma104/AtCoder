def main():
    N = int(input())
    T = [ord(c) for c in input().strip()]
    MOD = 998244353
    letter = {1 << i: T[i] for i in range(N)}
    dp = [0] * (1 << N)
    dp[0] = 1
    # 一番下の 1 の場所を求める代わりに、文字を番号順に見る
    for m in range(1, 1 << N):
        total = 0
        before = 0
        x = m
        i = 0
        while x:
            if x & 1:
                c = T[i]
                if c != before:
                    total += dp[m ^ 1 << i]
                    before = c
            x >>= 1
            i += 1
        dp[m] = total % MOD
    print(dp[-1])


main()
