import numpy as np

N, M, K = map(int, input().split())
A = list(map(int, input().split()))
MOD = 998244353
z = A.count(0)
binom = [1]
for j in range(1, z + 1):
    binom.append(binom[-1] * (z - j + 1) % MOD * pow(j, MOD - 2, MOD) % MOD)
binom = np.array(binom, dtype=np.int64)

# power[j][x] = x^j
x = np.arange(M + 1, dtype=np.int64)
power = np.ones((z + 1, M + 1), dtype=np.int64)
for j in range(1, z + 1):
    power[j] = power[j - 1] * x % MOD

total = 0
for v in range(1, M + 1):
    need = N - K + 1 - sum(1 for a in A if a >= v)
    if need > z:
        continue
    need = max(need, 0)
    ways = binom[need:] * power[need:, M - v + 1] % MOD
    ways = ways * power[:z - need + 1, v - 1][::-1] % MOD
    total += int(ways.sum())
print(total * pow(pow(M, z, MOD), MOD - 2, MOD) % MOD)
