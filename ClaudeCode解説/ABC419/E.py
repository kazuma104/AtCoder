import numpy as np

N, M, L = map(int, input().split())
A = list(map(int, input().split()))
x = np.arange(M)
INF = 1 << 40
dp = np.full(M, INF, dtype=np.int64)
dp[0] = 0
# shift[a][s] = (s - a) mod M
shift = (x - x[:, None]) % M
for i in range(L):
    cost = np.zeros(M, dtype=np.int64)
    for a in A[i::L]:
        cost += (x - a) % M
    dp = (dp[shift] + cost[:, None]).min(axis=0)
print(dp[0])
