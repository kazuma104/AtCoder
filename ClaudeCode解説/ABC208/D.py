import sys
import numpy as np
input = sys.stdin.readline

N, M = map(int, input().split())
INF = 10**12
d = np.full((N, N), INF, dtype=np.int64)
for i in range(N):
    d[i, i] = 0
for _ in range(M):
    a, b, c = map(int, input().split())
    d[a - 1, b - 1] = c

ans = 0
for k in range(N):
    d = np.minimum(d, d[:, k:k + 1] + d[k:k + 1, :])
    ans += int(d[d < INF].sum())
print(ans)
