def main():
    S = int(input())
    MOD = 10**9 + 7

    # dp[s] = 合計が s になる数列(各項3以上)の個数
    dp = [0] * (S + 1)
    dp[0] = 1  # 何も並べない、の1通り
    acc = 0  # dp[0] + dp[1] + ... + dp[s-3]
    for s in range(3, S + 1):
        acc = (acc + dp[s - 3]) % MOD
        dp[s] = acc
    print(dp[S])


if __name__ == "__main__":
    main()
