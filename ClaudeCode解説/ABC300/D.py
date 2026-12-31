from bisect import bisect_right
from math import isqrt

LIMIT = 300000
sieve = [True] * LIMIT
primes = []
for p in range(2, LIMIT):
    if sieve[p]:
        primes.append(p)
        for x in range(p * p, LIMIT, p):
            sieve[x] = False

N = int(input())
ans = 0
for i, a in enumerate(primes):
    if a**5 > N:
        break
    for j in range(i + 1, len(primes)):
        b = primes[j]
        count = bisect_right(primes, isqrt(N // (a * a * b))) - (j + 1)
        if count <= 0:  # これより大きい b でも c はない
            break
        ans += count
print(ans)
