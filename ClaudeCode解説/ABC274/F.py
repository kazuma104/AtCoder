import numpy as np

N, A = map(int, input().split())
data = np.array([list(map(int, input().split())) for _ in range(N)], dtype=np.int64)
W, X, V = data.T
best = 0
for i in range(N):
    d = X - X[i]
    v = V - V[i]
    base = int(W[(v == 0) & (d >= 0) & (d <= A)].sum())  # いつでも入っている魚
    moving = v != 0
    d, v, w = d[moving], v[moving], W[moving]
    t0 = -d / v  # 場所 0 を通る時刻
    t1 = (A - d) / v  # 場所 A を通る時刻
    start = np.maximum(np.minimum(t0, t1), 0)
    end = np.maximum(t0, t1)
    ok = end >= 0
    start, end, w = start[ok], end[ok], w[ok]
    if len(start) == 0:
        best = max(best, base)
        continue
    order = np.argsort(start)
    start, w_start = start[order], np.cumsum(w[order])
    order = np.argsort(end)
    end, w_end = end[order], np.concatenate([[0], np.cumsum(w[order])])
    # 同じ時刻の始まりは全部入れ、終わりがその時刻より前のものは引く
    inside = w_start[np.searchsorted(start, start, side="right") - 1]
    outside = w_end[np.searchsorted(end, start, side="left")]
    best = max(best, base + int((inside - outside).max()))
print(best)
