R, G, B, K = map(int, input().split())
MOD = 998244353
LIMIT = 2 * 10**6
fact = [1] * (LIMIT + 1)
for i in range(1, LIMIT + 1):
    fact[i] = fact[i - 1] * i % MOD


def inv(x):
    return pow(x, MOD - 2, MOD)


first = fact[G + B] * inv(fact[K] * fact[G - K] * fact[B] % MOD) % MOD
second = fact[R + B] * inv(fact[R - K] * fact[K + B] % MOD) % MOD
print(first * second % MOD)
