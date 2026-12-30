import sys
import heapq
from collections import Counter
import numpy as np

MOD = 998244353


def convolve(f, g):  # 最後の向きの畳み込み（mod）。何行でも同時に計算する
    n = f.shape[-1] + g.shape[-1] - 1
    return cyclic(f, g, 1 << max(1, (n - 1).bit_length()))[..., :n]


def cyclic(f, g, size):  # 長さ size でぐるっと回る畳み込み
    f1, f2 = np.fft.rfft(f >> 15, size), np.fft.rfft(f & 32767, size)
    g1, g2 = np.fft.rfft(g >> 15, size), np.fft.rfft(g & 32767, size)
    return combine(f1 * g1, f1 * g2 + f2 * g1, f2 * g2, size)


def combine(a, b, c, size):
    a = np.rint(np.fft.irfft(a, size)).astype(np.int64) % MOD
    b = np.rint(np.fft.irfft(b, size)).astype(np.int64) % MOD
    c = np.rint(np.fft.irfft(c, size)).astype(np.int64) % MOD
    return (((a << 15) + b) % MOD * 32768 + c) % MOD


def inverse(f, n):  # 1 ÷ f を x^(n-1) まで（f の定数項は 1）
    g = np.ones(1, dtype=np.int64)
    while len(g) < n:
        m = min(2 * len(g), n)
        h = convolve(f[:m], g)[:m]
        h = -h % MOD
        h[0] = (h[0] + 2) % MOD
        g = convolve(g, h)[:m]
    return g


N, M = map(int, input().split())
colors = Counter(input().split())
fact = [1] * (N + 1)
for i in range(1, N + 1):
    fact[i] = fact[i - 1] * i % MOD
inv = [1] * (N + 1)
inv[N] = pow(fact[N], MOD - 2, MOD)
for i in range(N, 0, -1):
    inv[i - 1] = inv[i] * i % MOD
fact = np.array(fact, dtype=np.int64)
inv = np.array(inv, dtype=np.int64)

# 1. 色ごとの多項式を全部掛ける（どれも x^1 から始まるので、x を外しておく）
same = Counter(colors.values())  # 個数が同じ色はまとめて累乗する
heap = [(1, -1, np.ones(1, dtype=np.int64))]
for number, (c, times) in enumerate(same.items()):
    f = fact[c - 1] * inv[:c] % MOD * inv[c - 1::-1][:c] % MOD
    f = f * fact[c] % MOD * inv[1:c + 1] % MOD
    result = np.ones(1, dtype=np.int64)
    while times > 0:
        if times & 1:
            result = convolve(result, f)
        times >>= 1
        if times:
            f = convolve(f, f)
    heapq.heappush(heap, (len(result), number, result))
while len(heap) > 1:
    a, b = heapq.heappop(heap), heapq.heappop(heap)
    f = convolve(a[2], b[2])
    heapq.heappush(heap, (len(f), b[1], f))
g = np.zeros(N + 1, dtype=np.int64)
g[len(colors):] = heap[0][2]
g = g * fact % MOD

# 2. 隣が同じ場所がちょうど s か所の並べ方
G = g[::-1]  # G[m] = g(N-m)
sign = inv.copy()
sign[1::2] = -sign[1::2] % MOD  # (-1)^i ÷ i!
h = convolve(G * fact % MOD, sign[::-1])[N:] * inv % MOD
a = h[:N][::-1]  # a[d] = 違う場所が d か所

# 3. a[d] ÷ (1 - d x) を 2 つずつまとめる
size = 1
while size < N:
    size *= 2
num = np.zeros((size, 1), dtype=np.int64)
num[:N, 0] = a
den = np.zeros((size, 2), dtype=np.int64)
den[:, 0] = 1
den[:N, 1] = -np.arange(N) % MOD
w = 1
while w < size:
    n1, n2 = np.fft.rfft(num >> 15, 2 * w), np.fft.rfft(num & 32767, 2 * w)
    # 分母は x^w の項を x^0 に回しても、FFT の結果は変わらない位置だけ符号を直す
    top = den[:, w:w + 1]
    flip = np.where(np.arange(w + 1) % 2 == 0, 1, -1)
    d1 = np.fft.rfft(den[:, :w] >> 15, 2 * w) + (top >> 15) * flip
    d2 = np.fft.rfft(den[:, :w] & 32767, 2 * w) + (top & 32767) * flip
    a1, a2, b1, b2 = n1[::2], n2[::2], n1[1::2], n2[1::2]
    c1, c2, e1, e2 = d1[::2], d2[::2], d1[1::2], d2[1::2]
    num = combine(a1 * e1 + b1 * c1, a1 * e2 + a2 * e1 + b1 * c2 + b2 * c1,
                  a2 * e2 + b2 * c2, 2 * w)
    d = combine(c1 * e1, c1 * e2 + c2 * e1, c2 * e2, 2 * w)
    den = np.zeros((d.shape[0], 2 * w + 1), dtype=np.int64)
    den[:, :2 * w] = d
    # 一番上の項は、回って定数項に足されている。定数項は必ず 1
    den[:, 2 * w] = (d[:, 0] - 1) % MOD
    den[:, 0] = 1
    w *= 2
answer = convolve(num[0][:M + 1], inverse(den[0], M + 1))
if len(answer) < M + 1:
    answer = np.concatenate([answer, np.zeros(M + 1 - len(answer), dtype=np.int64)])
print(*answer[1:M + 1].tolist())
