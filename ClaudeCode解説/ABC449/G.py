def main():
    MOD = 998244353
    N, M = map(int, input().split())
    inverse = [0, 1] + [0] * N
    for i in range(2, N + 1):
        inverse[i] = -(MOD // i) * inverse[MOD % i] % MOD
    # g[n] = C(M-1+n, n) を、9 おきに足したもの
    g = [0] * (N + 1)
    c = 1
    for n in range(N + 1):
        if n > 0:
            c = c * ((M - 1 + n) % MOD) % MOD * inverse[n] % MOD
        g[n] = (c + (g[n - 9] if n >= 9 else 0)) % MOD
    ans = 0
    c = 1  # (-1)^k C(M-1, k)
    for k in range(N // 10 + 1):
        if k > 0:
            c = -c * ((M - k) % MOD) % MOD * inverse[k] % MOD
        ans += c * g[N - 10 * k]
    print((ans - N // 9) % MOD)


main()
