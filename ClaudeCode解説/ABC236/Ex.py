from math import gcd


def main():
    N, M = map(int, input().split())
    D = list(map(int, input().split()))
    MOD = 998244353
    FULL = 1 << N
    sign = [1]  # (-1)^(s-1) × (s-1)!
    for s in range(1, N + 1):
        sign.append(-sign[-1] * s % MOD)
    lcm = [1] * FULL
    f = [0] * FULL
    for s in range(1, FULL):
        low = s & -s
        a, b = lcm[s ^ low], D[low.bit_length() - 1]
        lcm[s] = min(a // gcd(a, b) * b, M + 1)  # M を超えたら 0 個
        f[s] = M // lcm[s] % MOD * sign[bin(s).count("1") - 1] % MOD

    dp = [0] * FULL
    dp[0] = 1
    for s in range(1, FULL):
        low = s & -s
        rest = s ^ low
        total = 0
        t = rest
        while True:  # low を含むグループ low + t
            total += f[low | t] * dp[rest ^ t] % MOD
            if t == 0:
                break
            t = (t - 1) & rest
        dp[s] = total % MOD
    print(dp[-1])


main()
