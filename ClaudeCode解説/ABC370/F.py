import numpy as np

N, K = map(int, input().split())
A = np.array(input().split(), dtype=np.int64)
P = np.zeros(2 * N + 1, dtype=np.int64)
P[1:] = np.cumsum(np.concatenate([A, A]))
start = np.arange(N)


def good(x):  # 始まりにできる切れ目の個数
    step = np.append(np.searchsorted(P, P + x), 2 * N + 1)
    place = start
    k = K
    while k:
        if k & 1:
            place = step[place]
        k >>= 1
        if k:
            step = step[step]
    return int((place <= start + N).sum())


ok, ng = 0, int(P[N]) // K + 1
while ng - ok > 1:
    x = (ok + ng) // 2
    if good(x) > 0:
        ok = x
    else:
        ng = x
print(ok, N - good(ok))
