from math import isqrt
import numpy as np

L, R = map(int, input().split())
top = isqrt(R) + 1
small = np.ones(top + 1, dtype=bool)
small[:2] = False
for p in range(2, isqrt(top) + 1):
    if small[p]:
        small[p * p::p] = False
primes = np.flatnonzero(small)
# 2 乗以上のべき乗
powers = primes[primes * primes <= R]
base = powers
now = powers * powers
count = 0
while len(now):
    count += int(np.count_nonzero(now > L))
    ok = now <= R // base  # もう 1 回掛けても R 以下
    base = base[ok]
    now = now[ok] * base
# 区間ふるい：table[i] は L + 1 + i
n = R - L
table = np.ones(n, dtype=bool)
starts = np.maximum(primes * primes, -(-(L + 1) // primes) * primes) - (L + 1)
ok = starts < n
for p, s in zip(primes[ok].tolist(), starts[ok].tolist()):
    table[s::p] = False
if L == 0:
    table[0] = False
print(1 + count + int(np.count_nonzero(table)))
