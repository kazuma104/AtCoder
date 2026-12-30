N, M, K = map(int, input().split())
MOD = 10**9 + 7

total = 0
for d in range(1, N):
    total += d * (N - d) * M * M
for d in range(1, M):
    total += d * (M - d) * N * N

# C(NM-2, K-2)
top = bottom = 1
for i in range(K - 2):
    top = top * (N * M - 2 - i) % MOD
    bottom = bottom * (i + 1) % MOD
print(total * top * pow(bottom, MOD - 2, MOD) % MOD)
