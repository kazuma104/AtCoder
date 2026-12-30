import numpy as np

N, M = map(int, input().split())
A = list(map(int, input().split()))
songs = sorted((tuple(map(int, input().split())) for _ in range(M)), reverse=True)
limit = [sum(min(a, k) for a in A) for k in range(M + 1)]
top = limit[M]
LOW = -(1 << 60)
dp = np.full((M + 1, top + 1), LOW, dtype=np.int64)
dp[0, 0] = 0
for i, (b, c) in enumerate(songs):
    for k in range(i, -1, -1):  # k 曲 -> k + 1 曲
        n = limit[k + 1] + 1 - b  # 使える s の個数
        if n > 0:
            np.maximum(dp[k + 1, b:b + n], dp[k, :n] + c, out=dp[k + 1, b:b + n])
print(dp.max())
