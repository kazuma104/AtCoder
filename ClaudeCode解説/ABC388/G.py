import sys
import numpy as np

data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N = int(data[0])
A = data[1:N + 1]
L, R = data[N + 2::2] - 1, data[N + 3::2] - 1
need = np.searchsorted(A, 2 * A) - np.arange(N)
table = [need]  # table[j][i] = i から 2^j 個の最大
while 2 << len(table) - 1 <= N:
    w = 1 << len(table) - 1
    table.append(np.maximum(table[-1][:-w], table[-1][w:]))
    table[-2] = np.concatenate((table[-2], np.zeros(N - len(table[-2]), dtype=np.int64)))
table[-1] = np.concatenate((table[-1], np.zeros(N - len(table[-1]), dtype=np.int64)))
table = np.array(table)
level = np.zeros(N + 1, dtype=np.int64)  # level[n] = 2^j <= n となる最大の j
for n in range(2, N + 1):
    level[n] = level[n // 2] + 1
low = np.zeros(len(L), dtype=np.int64)  # low 組は作れる
high = (R - L + 1) // 2 + 1  # high 組は作れない
while (high - low > 1).any():
    K = (low + high) // 2
    j = level[K]
    j = np.where(K > 0, j, 0)
    top = np.maximum(table[j, L], table[j, L + np.maximum(K, 1) - (1 << j)])
    ok = (K == 0) | (top <= R - K + 1 - L)
    low = np.where(ok, K, low)
    high = np.where(ok, high, K)
print("\n".join(map(str, low.tolist())))
