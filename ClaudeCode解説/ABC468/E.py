def main():
    MOD = 998244353
    N = int(input())
    A = list(map(int, input().split()))
    double = [0, 0]  # P_0 から順に足した合計
    s = 0
    for a in A:
        s = (s + a) % MOD
        double.append((double[-1] + s) % MOD)
    inverse = [0, 1] + [0] * N
    ans = 0
    whole = double[N + 1]
    for L in range(1, N + 1):
        if L > 1:
            inverse[L] = -(MOD // L) * inverse[MOD % L] % MOD
        t = whole - double[L] - double[N - L + 1]
        ans += t * inverse[L] % MOD
    print(ans % MOD)


main()
