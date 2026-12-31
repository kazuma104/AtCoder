import numpy as np

N = int(input())
S = np.array(input().split(), dtype=np.uint64)
T = np.array(input().split(), dtype=np.uint64)
U = np.array(input().split(), dtype=np.uint64)
V = np.array(input().split(), dtype=np.uint64)


def fill_single(a, line, others, want, other_want):
    # 弱い行が1本だけのとき。others は弱い列の番号
    for j in others:
        satisfied = np.any(np.delete(a[:, j], line) == other_want[j])
        a[line, j] = want if satisfied else other_want[j]


answer = np.zeros((N, N), dtype=np.uint64)
for k in range(64):
    k = np.uint64(k)
    u = (U >> k) & np.uint64(1)
    v = (V >> k) & np.uint64(1)
    a = np.zeros((N, N), dtype=np.uint64)
    strong_row = S != u  # AND が 1、または OR が 0
    strong_col = T != v
    a[strong_row, :] = u[strong_row][:, None]
    a[:, strong_col] = v[strong_col][None, :]

    rows = np.nonzero(~strong_row)[0]  # 弱い行
    cols = np.nonzero(~strong_col)[0]  # 弱い列
    if len(rows) >= 2 and len(cols) >= 2:
        pattern = np.add.outer(np.arange(len(rows)), np.arange(len(cols))) % 2
        a[np.ix_(rows, cols)] = pattern.astype(np.uint64)  # 市松模様
    elif len(rows) == 1:
        fill_single(a, rows[0], cols, u[rows[0]], v)
    elif len(cols) == 1:
        fill_single(a.T, cols[0], rows, v[cols[0]], u)
    answer |= a << k

row_value = np.where(S == 0, np.bitwise_and.reduce(answer, axis=1), np.bitwise_or.reduce(answer, axis=1))
col_value = np.where(T == 0, np.bitwise_and.reduce(answer, axis=0), np.bitwise_or.reduce(answer, axis=0))
if (row_value == U).all() and (col_value == V).all():
    for row in answer.tolist():
        print(*row)
else:
    print(-1)
