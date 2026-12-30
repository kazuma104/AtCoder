import numpy as np
from heapq import heapify, heappush, heappop

N, M, K = map(int, input().split())
A = list(map(int, input().split())) if K > 0 else []
MOD = 998244353

SIZE = 2 * N + 5
fact = [1] * SIZE
for i in range(1, SIZE):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * SIZE
inv[-1] = pow(fact[-1], MOD - 2, MOD)
for i in range(SIZE - 1, 0, -1):
    inv[i - 1] = inv[i] * i % MOD


def comb(n, r):
    return fact[n] * inv[r] % MOD * inv[n - r] % MOD if 0 <= r <= n else 0


def multiply(f, g):
    if min(len(f), len(g)) <= 16:  # 短いときは、そのまま計算
        h = [0] * (len(f) + len(g) - 1)
        for i, a in enumerate(f):
            for j, b in enumerate(g):
                h[i + j] += a * b
        return [x % MOD for x in h]
    size = 1
    while size < len(f) + len(g) - 1:
        size *= 2
    f = np.array(f, dtype=np.int64)
    g = np.array(g, dtype=np.int64)
    # 上の位と下 15 ビットに分ける
    f1, f0 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g0 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)

    def back(x):
        return np.rint(np.fft.irfft(x, size)).astype(np.int64) % MOD

    h = back(f1 * g1) * pow(2, 30, MOD) + back(f1 * g0 + f0 * g1) * 32768 + back(f0 * g0)
    return (h[:len(f) + len(g) - 1] % MOD).tolist()


if K == 0:
    ans = comb(N + M - 1, 2 * M - 1)
else:
    polys = []
    for L in (A[0] - 1, N - A[-1]):  # 両端
        polys.append([comb(L + k, 2 * k) for k in range(L + 1)])
    for a, b in zip(A, A[1:]):  # 間
        L = b - a
        if L > 1:
            polys.append([comb(L + k, 2 * k + 1) for k in range(L)])
    heap = [(len(p), i) for i, p in enumerate(polys)]
    heapify(heap)
    while len(heap) > 1:  # 短いものから掛ける
        _, i = heappop(heap)
        _, j = heappop(heap)
        polys[i] = multiply(polys[i], polys[j])
        polys[j] = None
        heappush(heap, (len(polys[i]), i))
    result = polys[heap[0][1]]
    ans = result[M - K] if M - K < len(result) else 0
print(ans * fact[M - K] % MOD)
