import numpy as np

N, K = map(int, input().split())
A = np.sort(np.array(input().split(), dtype=np.int64))
index = np.arange(N + 1)
low = np.zeros(N + 1, dtype=np.int64)
low[1:] = np.searchsorted(A, A // 2, side="right")  # 半分以下の本数

f = index.copy()  # 0 回のときは、全部を青木が抜く
count = 0
while f[N] > K:
    g = f[low]
    g[0] = 0
    f = index + np.minimum.accumulate(g - index)
    count += 1
print(count, int(f[N]))
