N, P = map(int, input().split())
MOD = 998244353
p = P * pow(100, MOD - 2, MOD) % MOD
E = [0, 1]
for n in range(2, N + 1):
    E.append((1 + p * E[n - 2] + (1 - p) * E[n - 1]) % MOD)
print(E[N])
