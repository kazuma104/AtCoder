import numpy as np

N, X = map(int, input().split())
best = np.zeros((4, X + 1), dtype=np.int64)
for _ in range(N):
    v, a, c = map(int, input().split())
    best[v, c:] = np.maximum(best[v, c:], best[v, :X + 1 - c] + a)
low, high = 0, 10**9 + 1  # low は取れる、high は取れない
while high - low > 1:
    g = (low + high) // 2
    need = sum(int(np.searchsorted(best[v], g)) for v in (1, 2, 3))
    if need <= X:
        low = g
    else:
        high = g
print(low)
