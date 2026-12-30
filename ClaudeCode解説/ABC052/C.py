from collections import Counter

N = int(input())
MOD = 10**9 + 7

times = Counter()  # times[p] = N! に素数 p が何回入っているか
for x in range(2, N + 1):
    p = 2
    while p * p <= x:
        while x % p == 0:
            times[p] += 1
            x //= p
        p += 1
    if x > 1:
        times[x] += 1

ans = 1
for t in times.values():
    ans = ans * (t + 1) % MOD
print(ans)
