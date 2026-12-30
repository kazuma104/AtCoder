import numpy as np

N, A, B, C, D = map(int, input().split())
X = np.array(input().split(), dtype=np.int64)
S = np.concatenate([[0], np.cumsum(X)])


def window_min(e, width):  # e[i], ..., e[i + width - 1] の最小値
    size = 1
    while size * 2 <= width:
        e = np.minimum(e[:-size], e[size:])
        size *= 2
    if size < width:
        k = width - size
        e = np.minimum(e[:-k], e[k:])
    return e


small = {}  # (払う金額の種類, 残りの長さ) → 最小値の列
dp = np.zeros(N + 1, dtype=np.int64)  # 長さ 0
for n in range(N + 1):
    if n > 0:
        total = S[n:] - S[:-n]
        new = np.maximum(X[:N - n + 1] - dp[1:], X[n - 1:] - dp[:-1])
        for kind, cost, take in ((0, A, B), (1, C, D)):
            if n <= take:
                new = np.maximum(new, total - cost)
            else:
                new = np.maximum(new, total - cost - small.pop((kind, n - take)))
        dp = new
    e = dp + (S[n:] - S[:N - n + 1])
    for kind, take in ((0, B), (1, D)):
        if n > 0 and n + take <= N:
            small[kind, n] = window_min(e, take + 1)
print(int(dp[0]))
