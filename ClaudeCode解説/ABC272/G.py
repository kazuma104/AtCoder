import random
import numpy as np

N = int(input())
A = np.array(input().split(), dtype=np.int64)
sieve = np.ones(31700, dtype=bool)
sieve[:2] = False
for p in range(2, 179):
    if sieve[p]:
        sieve[p * p::p] = False
primes = np.nonzero(sieve)[0]


def find():
    checked = set()
    for _ in range(100):
        i, j = random.sample(range(N), 2)
        d = abs(int(A[i] - A[j]))
        candidates = [4] if d % 4 == 0 else []
        for p in primes[d % primes == 0].tolist():
            if p > 2:
                candidates.append(p)
            while d % p == 0:
                d //= p
        if d > 2:  # 残った大きな素数
            candidates.append(d)
        for m in candidates:
            r = int(A[i]) % m
            if (m, r) not in checked:
                checked.add((m, r))
                if 2 * np.count_nonzero(A % m == r) > N:
                    return m
    return -1


print(find())
