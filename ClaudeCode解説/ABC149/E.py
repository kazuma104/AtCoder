import numpy as np

N, M = map(int, input().split())
A = np.sort(np.array(input().split(), dtype=np.int64))
total = np.concatenate([[0], np.cumsum(A)])  # 累積和


def first(T):
    # 左手の人ごとに、和が T 以上になる最初の右手の位置
    return np.searchsorted(A, T - A)


ok, ng = 0, 2 * 10**5 + 1
while ng - ok > 1:
    T = (ok + ng) // 2
    if int((N - first(T)).sum()) >= M:
        ok = T
    else:
        ng = T

T = ok
position = first(T + 1)  # 和が T より大きい組
count = N - position
used = int(count.sum())
ans = int((A * count).sum() + (total[N] - total[position]).sum())
print(ans + (M - used) * T)
