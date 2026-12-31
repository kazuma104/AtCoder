import numpy as np

MOD = 998244353
N, K = map(int, input().split())
C = list(map(int, input().split()))

count = [0] * (N + 1)
factors = []
for c in C:
    factors.append(count[c])  # その色の i 人目なら (1 + ix)
    count[c] += 1


def multiply(a, b):
    # 行ごとの多項式の掛け算（15 ビットずつに分けて FFT）
    n = 2 * a.shape[1]
    a1, a0, b1, b0 = [np.fft.rfft(x, n) for x in (a >> 15, a & 32767, b >> 15, b & 32767)]
    high = np.rint(np.fft.irfft(a1 * b1, n)).astype(np.int64) % MOD
    middle = np.rint(np.fft.irfft(a1 * b0 + a0 * b1, n)).astype(np.int64) % MOD
    low = np.rint(np.fft.irfft(a0 * b0, n)).astype(np.int64) % MOD
    return (high * (2**30 % MOD) + middle * 2**15 + low) % MOD


size = 1
while size < N:
    size *= 2
# 1 + x * A(x) の A を、行ごとに持つ
A = np.array(factors + [0] * (size - N), dtype=np.int64).reshape(size, 1)
while len(A) > 1:
    a, b = A[0::2], A[1::2]
    length = a.shape[1]
    # (1 + x a)(1 + x b) = 1 + x (a + b + x a b)
    new = np.zeros((len(a), 2 * length), dtype=np.int64)
    new[:, :length] = a + b
    new[:, 1:] += multiply(a, b)[:, :2 * length - 1]
    A = new % MOD

poly = np.concatenate([[1], A[0]])  # poly[m] = 最小の回数が m の並び方の数
print(int(poly[:K + 1][K % 2::2].sum() % MOD))
