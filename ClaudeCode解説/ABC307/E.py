N, M = map(int, input().split())
MOD = 998244353
same, diff = 1, 0
for _ in range(N - 1):
    same, diff = diff, (same * (M - 1) + diff * (M - 2)) % MOD
print(M * diff % MOD)
