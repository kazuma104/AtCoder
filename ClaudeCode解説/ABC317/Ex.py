import numpy as np

MOD = 998244353


def split_fft(f, size):
    return np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)


def join(hh, hl, ll, size, n):
    a = np.rint(np.fft.irfft(hh, size)[..., :n]).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(hl, size)[..., :n]).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(ll, size)[..., :n]).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


def product(X, Y):  # 3×3 の多項式の行列の積（たくさんの組をまとめて）
    n = X.shape[-1] + Y.shape[-1] - 1
    size = 1 << (n - 1).bit_length()
    x1, x2 = split_fft(X, size)
    y1, y2 = split_fft(Y, size)

    def mul(p, q):
        return np.einsum("tijk,tjlk->tilk", p, q)

    return join(mul(x1, y1), mul(x1, y2) + mul(x2, y1), mul(x2, y2), size, n)


N, K = map(int, input().split())
A, B, C, D = (np.array(input().split(), dtype=np.int64) for _ in range(4))
# (f_{n-1}, f_n, Σ D f) の分子を、n = 2, 3, ..., N と進める行列（右から掛ける）
size = 1 << (N - 1).bit_length()
M = np.zeros((size, 3, 3, 2), dtype=np.int64)
M[:, range(3), range(3), 0] = 1
T = np.zeros((N - 1, 3, 3, 2), dtype=np.int64)
q1 = -A[1:] % MOD  # 1 - A_n x
T[:, 1, 0, 0] = T[:, 2, 2, 0] = 1
T[:, 1, 0, 1] = T[:, 2, 2, 1] = q1
T[:, 1, 1, 1] = B[:-1]
T[1:, 0, 1, 1] = C[:-2]
T[:, 1, 2, 1] = B[:-1] * D[1:]
T[1:, 0, 2, 1] = C[:-2] * D[2:]
M[:N - 1] = T
while len(M) > 1:
    M = product(M[0::2], M[1::2])
M = M[0]

ones = int(A.sum())  # 全部の分母 = (1 - x)^ones
Q = [1]
for i in range(1, ones + 1):
    Q.append(-Q[-1] * (ones - i + 1) % MOD * pow(i, MOD - 2, MOD) % MOD)
# 最初の分子は (0, 1, 0)
P = M[1, 1]
S = M[1, 2]
n = max(len(P), len(Q), len(S) + 1)
P = np.append(P, np.zeros(n - len(P), dtype=np.int64))
Q = np.array(Q + [0] * (n - len(Q)), dtype=np.int64)
Q[1:len(S) + 1] -= S
Q %= MOD
while K > 0:  # Bostan–Mori 法
    R = Q.copy()
    R[1::2] = -R[1::2] % MOD
    m = 2 * n - 1
    size = 1 << (m - 1).bit_length()
    p1, p2 = split_fft(np.stack([P, Q]), size)
    r1, r2 = split_fft(R, size)
    up, down = join(p1 * r1, p1 * r2 + p2 * r1, p2 * r2, size, m)
    P = up[K & 1::2]
    P = np.append(P, np.zeros(n - len(P), dtype=np.int64))
    Q = down[0::2]
    K >>= 1
print(int(P[0]) * pow(int(Q[0]), MOD - 2, MOD) % MOD)
