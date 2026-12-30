import numpy as np

N, M = map(int, input().split())
S = [input() for _ in range(N)]
MOD = 998244353
low = [0] * M
for j in range(M):
    for i in range(N):
        if S[i][j] == "#":
            low[j] = N - i
            break
dp = np.ones(N + 1, dtype=np.int64)
dp[:low[0]] = 0
for j in range(1, M):
    total = np.cumsum(dp) % MOD
    new = np.append(total[1:], total[-1])  # h' + 1 以下の合計
    new[:low[j]] = 0
    dp = new
print(int(dp.sum() % MOD))
