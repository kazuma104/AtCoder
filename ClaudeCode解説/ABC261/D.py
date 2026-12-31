import numpy as np

N, M = map(int, input().split())
X = list(map(int, input().split()))
bonus = np.zeros(N + 1, dtype=np.int64)
for _ in range(M):
    c, y = map(int, input().split())
    bonus[c] = y
dp = np.zeros(1, dtype=np.int64)  # i 回投げた後は、カウンタは 0 〜 i
for i in range(1, N + 1):
    new = np.empty(i + 1, dtype=np.int64)
    new[1:] = dp + X[i - 1] + bonus[1:i + 1]  # 表
    new[0] = dp.max()  # 裏
    dp = new
print(int(dp.max()))
