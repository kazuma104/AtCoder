import sys
from itertools import groupby
input = sys.stdin.readline

H, W, N = map(int, input().split())
cells = []
for i in range(N):
    r, c, a = map(int, input().split())
    cells.append((-a, r, c, i))
cells.sort()

row = [0] * (H + 1)
col = [0] * (W + 1)
ans = [0] * N
for _, group in groupby(cells, key=lambda x: x[0]):
    group = list(group)  # 同じ数のマス
    for _, r, c, i in group:
        ans[i] = max(row[r], col[c])
    for _, r, c, i in group:
        row[r] = max(row[r], ans[i] + 1)
        col[c] = max(col[c], ans[i] + 1)
print("\n".join(map(str, ans)))
