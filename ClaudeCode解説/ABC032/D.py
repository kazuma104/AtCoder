import numpy as np
from bisect import bisect_right

N, W = map(int, input().split())
items = [tuple(map(int, input().split())) for _ in range(N)]
values = [v for v, w in items]
weights = [w for v, w in items]


def enumerate_all(part):
    # 選び方を全部作る。(重さ, 価値) のリスト
    result = [(0, 0)]
    for v, w in part:
        result += [(a + w, b + v) for a, b in result]
    return result


if N <= 30:
    first = sorted(enumerate_all(items[:N // 2]))
    second = enumerate_all(items[N // 2:])
    keys = [w for w, v in first]
    best = []  # best[i] = first の i 番目までの最大の価値
    top = 0
    for w, v in first:
        top = max(top, v)
        best.append(top)
    ans = 0
    for w, v in second:
        if w <= W:
            ans = max(ans, v + best[bisect_right(keys, W - w) - 1])
elif max(weights) <= 1000:
    limit = min(W, sum(weights))
    dp = np.zeros(limit + 1, dtype=np.int64)  # dp[重さ] = 最大の価値
    for v, w in items:
        if w <= limit:
            dp[w:] = np.maximum(dp[w:], dp[:limit + 1 - w] + v)
    ans = int(dp.max())
else:
    total = sum(values)
    dp = np.full(total + 1, 10**15, dtype=np.int64)  # dp[価値] = 最小の重さ
    dp[0] = 0
    for v, w in items:
        dp[v:] = np.minimum(dp[v:], dp[:total + 1 - v] + w)
    ans = int(np.nonzero(dp <= W)[0].max())
print(ans)
