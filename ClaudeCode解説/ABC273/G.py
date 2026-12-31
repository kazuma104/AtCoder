N = int(input())
R = list(map(int, input().split()))
C = list(map(int, input().split()))
MOD = 998244353
S = sum(R)
if S != sum(C):
    print(0)
else:
    fact = [1] * (S + N + 1)
    for i in range(1, S + N + 1):
        fact[i] = fact[i - 1] * i % MOD
    a, b = R.count(2), C.count(2)
    half = (MOD + 1) // 2

    def comb(n, k):
        return fact[n] * pow(fact[k] * fact[n - k], MOD - 2, MOD) % MOD

    ans = 0
    for k in range(min(a, b) + 1):
        ways = comb(a, k) * comb(b, k) % MOD * fact[k] % MOD
        ans += ways * fact[S - 2 * k] % MOD * pow(half, a + b - k, MOD)
    print(ans % MOD)
