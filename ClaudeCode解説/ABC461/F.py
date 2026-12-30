import numpy as np

MOD = 998244353
N = int(input())
divisors = []
i = 1
while i * i <= N:
    if N % i == 0:
        divisors.append(i)
        if i * i < N:
            divisors.append(N // i)
    i += 1
D = np.array(sorted(divisors), dtype=np.int64)
LIMIT = 16
ways = np.zeros((len(D), LIMIT), dtype=np.int64)
total = np.zeros((len(D), LIMIT), dtype=np.int64)
ways[0, 0] = 1
for e in D.tolist():
    start = np.flatnonzero((N // e) % D == 0)  # d × e が N の約数になる d
    goal = np.searchsorted(D, D[start] * e)
    w, t = ways[start, :-1], total[start, :-1]
    ways[goal, 1:] = (ways[goal, 1:] + w) % MOD
    total[goal, 1:] = (total[goal, 1:] + t + e % MOD * w) % MOD
ans = 0
fact = 1
for k in range(1, LIMIT):
    fact = fact * k % MOD
    ans += fact * int(total[-1, k])
print(ans % MOD)
