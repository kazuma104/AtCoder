import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
P, A, B = data[1:1 + 3 * N].reshape(N, 3).T
X = data[2 + 3 * N:]
TOP = 1000
t = np.arange(TOP + 1)
f = np.zeros((N + 1, TOP + 1), dtype=np.int32)
f[N] = t
for i in range(N - 1, -1, -1):
    p, a, b = int(P[i]), int(A[i]), int(B[i])
    f[i, :p + 1] = f[i + 1, a:a + p + 1]
    f[i, p + 1:] = f[i + 1, np.maximum(0, t[p + 1:] - b)]
down = np.concatenate((np.zeros(1, dtype=np.int64), np.cumsum(B)))
k = np.searchsorted(down, X - TOP)  # X - down[k] <= 1000 となる最初の k
late = k > N  # 最後まで 1000 より大きい
k = np.minimum(k, N)
rest = X - down[k]
ans = np.where(late, rest, f[k, np.minimum(rest, TOP)])
print("\n".join(map(str, ans.tolist())))
