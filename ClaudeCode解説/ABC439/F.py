def main():
    MOD = 998244353
    N = int(input())
    P = list(map(int, input().split()))
    count = [0] * (N + 1)
    total = [0] * (N + 1)
    everything = 0  # f の合計
    ans = 0
    for p in P:
        c = s = 0
        i = p
        while i:
            c += count[i]
            s += total[i]
            i &= i - 1
        ans += everything - s  # P_j が p より大きい f の合計
        f = (everything + c) % MOD
        everything = (everything + f) % MOD
        i = p
        while i <= N:
            count[i] += 1
            total[i] = (total[i] + f) % MOD
            i += i & -i
    print(ans % MOD)


main()
