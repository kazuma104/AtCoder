import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
a, b = data[2::2], data[3::2]
rows, cols = np.unique(a), np.unique(b)
down, up = np.unique(a - b), np.unique(a + b)
ans = (N - len(rows)) * (N - len(cols))


def rest(low, high, *cuts):  # low 〜 high のうち、cuts にないものの個数
    i = np.concatenate(cuts)
    i = np.unique(i[(low <= i) & (i <= high)])
    return high - low + 1 - len(i)


for d in down.tolist():  # i - j = d
    ans -= rest(max(1, 1 + d), min(N, N + d), rows, cols + d)
for s in up.tolist():  # i + j = s
    t = s + down
    cross = t[t % 2 == 0] // 2
    ans -= rest(max(1, s - N), min(N, s - 1), rows, s - cols, cross)
print(ans)
