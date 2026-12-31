N, M, K = map(int, input().split())
MOD = 998244353

comb = 1  # C(N-1, k)
total = 0
for k in range(K + 1):
    total += comb * M * pow(M - 1, N - 1 - k, MOD)
    comb = comb * (N - 1 - k) % MOD * pow(k + 1, MOD - 2, MOD) % MOD
print(total % MOD)
