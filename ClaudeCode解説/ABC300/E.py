from functools import lru_cache

N = int(input())
MOD = 998244353
fifth = pow(5, MOD - 2, MOD)
count = []
for p in (2, 3, 5):
    e = 0
    while N % p == 0:
        N //= p
        e += 1
    count.append(e)


@lru_cache(maxsize=None)
def f(x, y, z):
    if x < 0 or y < 0 or z < 0:
        return 0
    if x == y == z == 0:
        return 1
    total = f(x - 1, y, z) + f(x, y - 1, z) + f(x - 2, y, z) + f(x, y, z - 1) + f(x - 1, y - 1, z)
    return total * fifth % MOD


print(f(*count) if N == 1 else 0)
