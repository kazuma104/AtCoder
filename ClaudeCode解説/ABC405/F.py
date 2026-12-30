import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
M = int(data[1])
A, B = data[2:2 + 2 * M:2], data[3:2 + 2 * M:2]
C, D = data[3 + 2 * M::2], data[4 + 2 * M::2]
# 線分のはしを順に並べ、depth[i] = i 個のはしを過ぎた後の深さ
ends = np.concatenate((A, B))
change = np.concatenate((np.ones(M, dtype=np.int64), -np.ones(M, dtype=np.int64)))
order = np.argsort(ends)
ends = ends[order]
depth = np.concatenate((np.zeros(1, dtype=np.int64), np.cumsum(change[order])))
l = np.searchsorted(ends, C)  # C より前にあるはしの個数
r = np.searchsorted(ends, D)
length = r - l + 1
level = np.zeros(len(depth) + 1, dtype=np.int64)
for n in range(2, len(level)):
    level[n] = level[n >> 1] + 1
best = np.zeros(len(C), dtype=np.int64)
table = depth
k = 0
while (1 << k) <= len(depth):  # 長さ 2^k の区間の最小の表を、順に作りながら答える
    q = np.flatnonzero(level[length] == k)
    best[q] = np.minimum(table[l[q]], table[r[q] - (1 << k) + 1])
    w = 1 << k
    table = np.minimum(table[:-w], table[w:]) if len(table) > w else table[:0]
    k += 1
print("\n".join(map(str, (depth[l] + depth[r] - 2 * best).tolist())))
