import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, K = int(data[0]), int(data[1])
d = data[2:2 + N * N].reshape(N, N).copy()
for k in range(N):
    d = np.minimum(d, d[:, k:k + 1] + d[k:k + 1])


def extend(a):  # a[..., u] + d[u][v] の、u についての最小
    result = a.copy()
    for u in range(N):
        np.minimum(result, a[:, u:u + 1] + d[u], out=result)
    return result


g = [None] * (1 << K)
f = [None] * (1 << K)
f[0] = d
for S in range(1, 1 << K):
    if S & (S - 1) == 0:
        g[S] = d[S.bit_length() - 1:S.bit_length()]
    else:
        best = None
        T = (S - 1) & S
        while T:
            if T > S ^ T:  # 同じ分け方を 2 回試さない
                x = g[T] + g[S ^ T]
                best = x if best is None else np.minimum(best, x)
            T = (T - 1) & S
        g[S] = extend(best)
    best = None
    T = S
    while T:
        x = g[T] + f[S ^ T]
        best = x if best is None else np.minimum(best, x)
        T = (T - 1) & S
    f[S] = extend(best)
p = 3 + N * N
s, t = data[p::2] - 1, data[p + 1::2] - 1
print("\n".join(map(str, f[-1][s, t].tolist())))
