from math import gcd


def prime_factors(n):
    primes = []
    p = 2
    while p * p <= n:
        if n % p == 0:
            primes.append(p)
            while n % p == 0:
                n //= p
        p += 1
    if n > 1:
        primes.append(n)
    return primes


for _ in range(int(input())):
    K = int(input())
    if K % 2 == 0:
        K //= 2
    m = 9 * K
    if gcd(10, m) != 1:
        print(-1)
        continue
    phi = m
    for p in prime_factors(m):
        phi = phi // p * (p - 1)
    order = phi
    for p in prime_factors(phi):
        while order % p == 0 and pow(10, order // p, m) == 1:
            order //= p
    print(order)
