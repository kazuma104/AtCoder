r1, c1, r2, c2 = map(int, input().split())
MOD = 10**9 + 7

SIZE = r2 + c2 + 3
fact = [1] * SIZE
for i in range(1, SIZE):
    fact[i] = fact[i - 1] * i % MOD


def g(r, c):
    bottom = fact[r + 1] * fact[c + 1] % MOD
    return fact[r + c + 2] * pow(bottom, MOD - 2, MOD) - 1


print((g(r2, c2) - g(r1 - 1, c2) - g(r2, c1 - 1) + g(r1 - 1, c1 - 1)) % MOD)
