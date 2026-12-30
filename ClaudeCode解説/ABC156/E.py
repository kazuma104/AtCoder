n, k = map(int, input().split())
MOD = 10**9 + 7

fact = [1] * (n + 1)
for i in range(1, n + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (n + 1)
inv[n] = pow(fact[n], MOD - 2, MOD)
for i in range(n, 0, -1):
    inv[i - 1] = inv[i] * i % MOD


def comb(a, b):
    return fact[a] * inv[b] % MOD * inv[a - b] % MOD


print(sum(comb(n, i) * comb(n - 1, i) for i in range(min(n - 1, k) + 1)) % MOD)
