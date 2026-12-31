import sys
import numpy as np

data = sys.stdin.buffer.read().split()
N, Q = int(data[0]), int(data[1])
black = np.array([list(s) for s in data[2:2 + N]]) == ord("B")
S = np.zeros((N + 1, N + 1), dtype=np.int64)
S[1:, 1:] = black.cumsum(axis=0).cumsum(axis=1)
A, B, C, D = np.array(data[2 + N:], dtype=np.int64).reshape(Q, 4).T


def count(x, y):
    p, a = np.divmod(x, N)
    q, b = np.divmod(y, N)
    return p * q * S[N, N] + p * S[N, b] + q * S[a, N] + S[a, b]


ans = count(C + 1, D + 1) - count(A, D + 1) - count(C + 1, B) + count(A, B)
print("\n".join(map(str, ans.tolist())))
