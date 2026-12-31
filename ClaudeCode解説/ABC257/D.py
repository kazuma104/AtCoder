import numpy as np

N = int(input())
data = np.array([list(map(int, input().split())) for _ in range(N)], dtype=np.int64)
x, y, p = data.T
distance = np.abs(x[:, None] - x) + np.abs(y[:, None] - y)
D = -(-distance // p[:, None])  # 切り上げの割り算
for k in range(N):
    D = np.minimum(D, np.maximum(D[:, k, None], D[k]))
print(D.max(axis=1).min())
