import numpy as np

N, K = map(int, input().split())
MOD = 998244353
LIMIT = 10**6 + 1
is_prime = np.ones(LIMIT + 1, dtype=bool)
is_prime[:2] = False
for i in range(2, int(LIMIT**0.5) + 1):
    if is_prime[i]:
        is_prime[i * i::i] = False
primes = np.flatnonzero(is_prime).tolist()


def exponent(n, p):  # n! の中の p の個数
    total = 0
    while n:
        n //= p
        total += n
    return total


first = N - K + 1
rest = np.arange(first, N + 1, dtype=np.int64)  # N-K+1 〜 N
ans = 1
for p in primes:
    if p > N:
        break
    e = exponent(N, p) - exponent(K, p) - exponent(N - K, p)
    ans = ans * (e + 1) % MOD
    q = p
    while q <= N:  # q = p, p^2, ... の倍数を p で割る
        start = -first % q
        if start >= K:
            break
        rest[start::q] //= p
        q *= p
large = int((rest > 1).sum())
print(ans * pow(2, large, MOD) % MOD)
