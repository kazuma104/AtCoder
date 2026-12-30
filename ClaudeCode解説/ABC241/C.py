import numpy as np

N = int(input())
A = np.array([[c == "#" for c in input()] for _ in range(N)], dtype=np.int64)
M = N - 5  # 6 マス並びの始まりの数

best = 0
best = max(best, sum(A[:, k:k + M] for k in range(6)).max())  # 横
best = max(best, sum(A[k:k + M, :] for k in range(6)).max())  # 縦
B = A[:, ::-1]  # 左右を反対にしたもの
best = max(best, sum(A[k:k + M, k:k + M] for k in range(6)).max())  # ななめ
best = max(best, sum(B[k:k + M, k:k + M] for k in range(6)).max())
print("Yes" if best >= 4 else "No")
