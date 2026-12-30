import numpy as np

W = int(input())
N, K = map(int, input().split())

# dp[k, w] = k 枚以下、幅 w 以下で得られる最大の重要度
dp = np.zeros((K + 1, W + 1), dtype=np.int64)
for _ in range(N):
    A, B = map(int, input().split())
    if A > W:
        continue
    put = dp[:-1, :W + 1 - A] + B  # この画像を入れた場合
    dp[1:, A:] = np.maximum(dp[1:, A:], put)

print(dp[K, W])
