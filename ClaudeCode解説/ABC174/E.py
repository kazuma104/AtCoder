import numpy as np

N, K = map(int, input().split())
A = np.array(input().split(), dtype=np.int64)
ng, ok = 0, 10**9
while ok - ng > 1:
    x = (ok + ng) // 2
    if int(((A - 1) // x).sum()) <= K:  # 切る回数の合計
        ok = x
    else:
        ng = x
print(ok)
