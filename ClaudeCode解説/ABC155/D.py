import numpy as np

N, K = map(int, input().split())
A = np.sort(np.array(input().split(), dtype=np.int64))
minus = A[A < 0]
plus = A[A > 0]
zeros = N - len(minus) - len(plus)
squares = A * A


def count(T):
    # 積が T 以下の組の数
    c = int(np.searchsorted(A, T // plus, side="right").sum())
    c += N * len(minus) - int(np.searchsorted(A, -(T // -minus)).sum())
    if T >= 0:
        c += N * zeros
    c -= int((squares <= T).sum())  # 自分自身との組
    return c // 2


ng, ok = -10**18 - 1, 10**18
while ok - ng > 1:
    middle = (ok + ng) // 2
    if count(middle) >= K:
        ok = middle
    else:
        ng = middle
print(ok)
