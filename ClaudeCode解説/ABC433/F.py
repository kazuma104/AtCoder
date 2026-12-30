def main():
    S = list(map(int, input().strip()))
    MOD = 998244353
    n = len(S)
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % MOD
    inv = [1] * (n + 1)
    inv[n] = pow(fact[n], -1, MOD)
    for i in range(n, 0, -1):
        inv[i - 1] = inv[i] * i % MOD
    left = [0] * 11
    right = [0] * 11
    for d in S:
        right[d] += 1
    ans = 0
    for d in S:
        a, b = left[d], right[d + 1]
        if b > 0:
            ans += fact[a + b] * inv[b - 1] % MOD * inv[a + 1] % MOD
        left[d] += 1
        right[d] -= 1
    print(ans % MOD)


main()
