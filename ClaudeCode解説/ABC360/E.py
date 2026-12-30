N, K = map(int, input().split())
MOD = 998244353
move = 2 * pow(N * N, -1, MOD) % MOD  # 決まった場所へ移る確率
p = 1
for _ in range(K):
    p = (p * (1 - move * (N - 1)) + (1 - p) * move) % MOD
print((p + (1 - p) * (N + 2) * pow(2, -1, MOD)) % MOD)
