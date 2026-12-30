import sys
import random
import numpy as np


def multiply(a, b):  # 係数が 0 か 1 の多項式としての掛け算（64 ビットに収める）
    result = 0
    while b:
        if b & 1:
            result ^= a
        b >>= 1
        a <<= 1
        if a >> 64:
            a ^= (1 << 64) | 27  # x^64 = x^4 + x^3 + x + 1
    return result


def make_table(r):  # r を掛けるための、8 ビットずつの表
    tables = []
    for block in range(8):
        table = [0] * 256
        for bit in range(8):
            x = multiply(r, 1 << (8 * block + bit))
            for i in range(1 << bit):
                table[1 << bit | i] = table[i] ^ x
        tables.append(np.array(table, dtype=np.uint64))
    return tables


data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
N, Q = int(data[0]), int(data[1])
A = data[2:2 + N]
a, b, c, d, e, f = data[2 + N:].reshape(Q, 6).T
a, c, e = a - 1, c - 1, e - 1  # 0 から数える

r = random.getrandbits(64)
H = [A.astype(np.uint64)]
while 2 << (len(H) - 1) <= N:
    last = H[-1]
    half = 1 << (len(H) - 1)
    front = last[:-half]
    value = last[half:].copy()
    for block, table in enumerate(make_table(r)):
        value ^= table[((front >> np.uint64(8 * block)) & np.uint64(255)).astype(np.int64)]
    H.append(value)
    r = multiply(r, r)

length1, length2 = b - a, f - e
short = np.minimum(length1, length2)
p = np.zeros(Q, dtype=np.int64)  # 最初の p 個は同じ
for k in range(len(H) - 1, -1, -1):
    h = H[k]
    ok = np.nonzero(p + (1 << k) <= short)[0]
    q = p[ok]
    same = h[a[ok] + q] ^ h[c[ok] + q] == h[e[ok] + q]
    p[ok[same]] += 1 << k
end = p == short
q = np.where(end, 0, p)
smaller = (A[a + q] ^ A[c + q]) < A[e + q]
answer = np.where(end, length1 < length2, smaller)
print("\n".join(np.where(answer, "Yes", "No").tolist()))
