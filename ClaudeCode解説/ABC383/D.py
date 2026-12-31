from math import isqrt

N = int(input())
M = isqrt(N)
sieve = bytearray([1]) * (M + 1)
sieve[:2] = b"\0\0"[:M + 1]
for p in range(2, isqrt(M) + 1):
    if sieve[p]:
        sieve[p * p::p] = bytes(len(range(p * p, M + 1, p)))
count = [0] * (M + 1)  # n 以下の素数の個数
c = 0
for i in range(M + 1):
    c += sieve[i]
    count[i] = c
ans = 0
for p in range(2, isqrt(M) + 1):
    if sieve[p]:
        ans += count[M // p] - count[p]
        if p**8 <= N:
            ans += 1
print(ans)
