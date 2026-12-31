from math import comb

N, K = map(int, input().split())
MOD = 10**9 + 7
for i in range(1, K + 1):
    print(comb(K - 1, i - 1) * comb(N - K + 1, i) % MOD)
