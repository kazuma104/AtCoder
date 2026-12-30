def main():
    N, A, B, C = map(int, input().split())
    MOD = 998244353
    fact = [1] * (N + 1)
    for i in range(1, N + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (N + 1)
    inv[N] = pow(fact[N], MOD - 2, MOD)
    for i in range(N, 0, -1):
        inv[i - 1] = inv[i] * i % MOD

    a = b = c = 1  # S(0, A), S(0, B), S(0, C)
    ia, ib, ic = inv[A], inv[B], inv[C]
    ans = 0
    for n in range(N + 1):
        ways = inv[n] * inv[N - n] % MOD * a % MOD * b % MOD * c % MOD
        if (N - n) % 2 == 0:
            ans += ways
        else:
            ans -= ways
        # S(n+1, k) = 2 S(n, k) - C(n, k)
        f = fact[n]
        a = (2 * a - (f * ia % MOD * inv[n - A] if n >= A else 0)) % MOD
        b = (2 * b - (f * ib % MOD * inv[n - B] if n >= B else 0)) % MOD
        c = (2 * c - (f * ic % MOD * inv[n - C] if n >= C else 0)) % MOD
    print(ans % MOD * fact[N] % MOD)


main()
