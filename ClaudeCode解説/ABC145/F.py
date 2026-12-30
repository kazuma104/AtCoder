import numpy as np

N, K = map(int, input().split())
H = np.array([0] + list(map(int, input().split())), dtype=np.int64)  # 先頭に高さ 0 の列
INF = 10**15

dp = np.full(N + 1, INF, dtype=np.int64)
dp[0] = 0
for _ in range(N - K):  # 残す列を1つずつ増やす
    new = np.full(N + 1, INF, dtype=np.int64)
    for i in range(1, N + 1):
        new[i] = (dp[:i] + np.maximum(0, H[i] - H[:i])).min()
    dp = new
print(int(dp.min()))
