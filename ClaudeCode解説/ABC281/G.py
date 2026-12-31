import numpy as np

N, M = map(int, input().split())
comb = np.zeros((N + 1, N + 1), dtype=np.int64)
comb[:, 0] = 1
for i in range(1, N + 1):
    comb[i, 1:] = (comb[i - 1, 1:] + comb[i - 1, :-1]) % M
# link[k][j] = (2^k - 1)^j
base = np.array([(pow(2, k, M) - 1) % M for k in range(N + 1)], dtype=np.int64)
link = np.ones((N + 1, N + 1), dtype=np.int64)
for j in range(1, N + 1):
    link[:, j] = link[:, j - 1] * base % M
inside = np.array([pow(2, j * (j - 1) // 2, M) for j in range(N + 1)], dtype=np.int64)

dp = np.zeros((N + 1, N + 1), dtype=np.int64)
dp[1, 1] = 1
for i in range(1, N - 1):  # i 個使った状態から配る
    rest = N - 1 - i
    j = np.arange(1, rest + 1)
    ways = (dp[i, 1:i + 1, None] * link[1:i + 1, 1:rest + 1] % M).sum(axis=0) % M
    ways = ways * comb[rest, j] % M * inside[j] % M
    dp[i + j, j] = (dp[i + j, j] + ways) % M
print(int((dp[N - 1] * base % M).sum() % M))
