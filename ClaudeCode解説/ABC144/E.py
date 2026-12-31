import numpy as np

N, K = map(int, input().split())
A = np.sort(np.array(input().split(), dtype=np.int64))  # 小さい順
F = np.sort(np.array(input().split(), dtype=np.int64))[::-1]  # 大きい順

ng, ok = -1, 10**12
while ok - ng > 1:
    T = (ok + ng) // 2
    training = int(np.maximum(0, A - T // F).sum())
    if training <= K:
        ok = T
    else:
        ng = T
print(ok)
