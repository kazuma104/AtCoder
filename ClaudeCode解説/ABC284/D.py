from math import isqrt
import numpy as np

LIMIT = 2100000
sieve = np.ones(LIMIT, dtype=bool)
sieve[:2] = False
for i in range(2, isqrt(LIMIT) + 1):
    if sieve[i]:
        sieve[i * i::i] = False
primes = np.nonzero(sieve)[0]

for _ in range(int(input())):
    N = int(input())
    x = int(primes[np.argmax(N % primes == 0)])  # 割り切れる最小の素数
    if N % (x * x) == 0:
        print(x, N // (x * x))
    else:
        print(isqrt(N // x), x)
