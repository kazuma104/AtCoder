def main():
    MOD = 998244353
    A, B, C, D = map(int, input().split())
    n = A + B + C + D
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (n + 1)
    inv[n] = pow(fact[n], -1, MOD)
    for i in range(n, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    ans = 0
    for i in range(B + 1):
        x = fact[A - 1 + i] * inv[i] % MOD
        m = B - i + D
        ans += fact[m + C] * inv[m] % MOD * x % MOD
    print(ans * inv[A - 1] % MOD * inv[C] % MOD)


main()
