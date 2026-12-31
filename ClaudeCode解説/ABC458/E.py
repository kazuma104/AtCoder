def main():
    MOD = 998244353
    a, b, c = map(int, input().split())
    size = a + b + c + 1
    fact = [1] * (size + 1)
    for i in range(1, size + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (size + 1)
    inv[size] = pow(fact[size], -1, MOD)
    for i in range(size, 0, -1):
        inv[i - 1] = inv[i] * i % MOD

    def C(n, k):
        if k < 0 or k > n:
            return 0
        return fact[n] * inv[k] % MOD * inv[n - k] % MOD

    ans = 0
    for k in range(1, min(a, b) + 1):
        ans += C(b + 1, k) * C(a - 1, k - 1) % MOD * C(c + b - k, b - k) % MOD
    print(ans % MOD)


main()
