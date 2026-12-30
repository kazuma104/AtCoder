import sys
import numpy as np

N, X, K = map(int, input().split())
items = []
for _ in range(N):
    p, u, c = map(int, input().split())
    items.append((c, p, u))
items.sort()
before = np.zeros(X + 1, dtype=np.int64)
now = before
color = 0
for c, p, u in items:
    if c != color:
        before = np.maximum(before, now)
        now = np.full(X + 1, -10**18, dtype=np.int64)
        color = c
    best = np.maximum(now[:X + 1 - p], before[:X + 1 - p] + K) + u
    now[p:] = np.maximum(now[p:], best)
print(max(before.max(), now.max()))
