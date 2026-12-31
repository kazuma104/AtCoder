def main():
    N = int(input())
    A = list(map(int, input().split()))
    MOD = 998244353
    dp = 1
    high = low = 0
    maxs, mins = [], []  # (値, dp の合計) のスタック
    for a in A:
        weight = dp  # 最大が a になる j の、dp の合計
        while maxs and maxs[-1][0] <= a:
            value, w = maxs.pop()
            high -= value * w
            weight += w
        maxs.append((a, weight))
        high = (high + a * weight) % MOD

        weight = dp
        while mins and mins[-1][0] >= a:
            value, w = mins.pop()
            low -= value * w
            weight += w
        mins.append((a, weight))
        low = (low + a * weight) % MOD

        dp = (high - low) % MOD
    print(dp)


main()
