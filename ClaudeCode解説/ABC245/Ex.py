from math import comb


def main():
    K, N, M = map(int, input().split())
    MOD = 998244353

    def solve(p, e):
        base = pow(p - 1, K - 1, MOD) * pow(p, (e - 1) * (K - 1), MOD) % MOD

        def g(v):  # ちょうど v 回割れる、決まった 1 つの値になる列の数
            return base * (comb(v + K - 1, v) % MOD) % MOD

        n = N % p**e
        if n != 0:
            v = 0
            while n % p == 0:
                n //= p
                v += 1
            return g(v)
        total = pow(p, e * K, MOD)
        for v in range(e):
            total -= g(v) * (p**(e - v - 1) * (p - 1) % MOD)
        return total % MOD

    ans = 1
    m = M
    p = 2
    while p * p <= m:
        if m % p == 0:
            e = 0
            while m % p == 0:
                m //= p
                e += 1
            ans = ans * solve(p, e) % MOD
        p += 1
    if m > 1:
        ans = ans * solve(m, 1) % MOD
    print(ans)


main()
