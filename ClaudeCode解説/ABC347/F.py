import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, M = int(data[0]), int(data[1])
A = data[2:].reshape(N, N)
total = np.zeros((N + 1, N + 1), dtype=np.int64)
total[1:, 1:] = A.cumsum(axis=0).cumsum(axis=1)
S = total[M:, M:] - total[:-M, M:] - total[M:, :-M] + total[:-M, :-M]
n = N - M + 1
up = np.maximum.accumulate
best = 0
for _ in range(4):
    row = S.max(axis=1)
    above = up(row)  # i 以下の行での最大
    below = up(row[::-1])[::-1]  # i 以上の行での最大
    if n > 2 * M:  # 3 段に分ける
        best = max(best, (above[:n - 2 * M] + row[M:n - M] + below[2 * M:]).max())
    if n > M:  # 上に 2 つ、下に 1 つ
        columns = up(S, axis=0)
        UL = up(columns, axis=1)
        UR = up(columns[:, ::-1], axis=1)[:, ::-1]
        two = (UL[:, :n - M] + UR[:, M:]).max(axis=1)
        best = max(best, (two[:n - M] + below[M:]).max())
    S = np.rot90(S)
print(best)
