n, a, b = map(int, input().split())
MOD = 10**9 + 7


def comb(n, r):
    top = bottom = 1
    for i in range(r):
        top = top * (n - i) % MOD
        bottom = bottom * (i + 1) % MOD
    return top * pow(bottom, MOD - 2, MOD) % MOD


print((pow(2, n, MOD) - 1 - comb(n, a) - comb(n, b)) % MOD)
