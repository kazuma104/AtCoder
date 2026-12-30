import numpy as np

S = input()
n = len(S)
top = 10**n
sieve = np.ones(top, dtype=bool)
sieve[:2] = False
i = 2
while i * i < top:
    if sieve[i]:
        sieve[i * i::i] = False
    i += 1
primes = np.flatnonzero(sieve)
primes = primes[primes >= 10 ** (n - 1)]
digits = [primes // 10 ** (n - 1 - i) % 10 for i in range(n)]
ok = np.ones(len(primes), dtype=bool)
for i in range(n):
    for j in range(i):
        ok &= (digits[i] == digits[j]) == (S[i] == S[j])
primes = primes[ok]
print(primes[0] if len(primes) else -1)
