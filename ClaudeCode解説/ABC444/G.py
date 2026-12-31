import sys
import numpy as np

MOD = 998244353
data = list(map(int, sys.stdin.read().split()))
A, B, C = data[0], data[1], data[2]
size = C * C
U, V = np.divmod(np.arange(size), C)  # 番号 u * C + v を、余り (u, v) に直す


def times(t, u, v):  # 表 t の全部の数に、u + v i を掛けた表
    place = (U * u - V * v) % C * C + (U * v + V * u) % C
    high = np.bincount(place, t >> 15, size).astype(np.int64) % MOD
    low = np.bincount(place, t & 32767, size).astype(np.int64)
    return ((high << 15) + low) % MOD


def mul(x, y):
    return (x[0] * y[0] - x[1] * y[1]) % C, (x[0] * y[1] + x[1] * y[0]) % C


def power(x, n):
    r = (1 % C, 0)
    while n:
        if n & 1:
            r = mul(r, x)
        x = mul(x, x)
        n >>= 1
    return r


def single(x):  # 1 つの数だけの表
    t = np.zeros(size, dtype=np.int64)
    t[x[0] * C + x[1]] = 1
    return t


def split(p, E):  # p = a^2 + b^2 の素数の表
    for a in range(1, 10):
        for b in range(1, a):
            if a * a + b * b == p:
                x, y = (a % C, b % C), (a % C, -b % C)
    s = single((1 % C, 0))  # S_m
    before = np.zeros(size, dtype=np.int64)  # S_{m-1}
    m = 0
    for bit in bin(E)[2:]:
        # m -> 2 m
        s = (times(s, *power(y, m)) + times(before, *power(x, m + 1))) % MOD
        before = (times(before, *power(y, m)) + times(before, *power(x, m))) % MOD
        m *= 2
        if bit == "1":  # m -> m + 1
            before = s
            m += 1
            s = (times(s, *y) + single(power(x, m))) % MOD
    return s


ans = single((1 % C, 0))
ans = sum(times(ans, u, v) for u, v in ((1, 0), (0, 1), (-1, 0), (0, -1))) % MOD
for i in range(4, len(data), 2):
    p, E = data[i], data[i + 1]
    if p == 2:
        ans = times(ans, *power((1 % C, 1 % C), E))
    elif p % 4 == 3:
        ans = times(ans, *power((p % C, 0), E // 2)) * (E % 2 == 0)
    else:
        t = split(p, E)
        new = np.zeros(size, dtype=np.int64)
        for k in np.flatnonzero(t).tolist():
            new = (new + times(ans, k // C, k % C) * int(t[k])) % MOD
        ans = new
print(int(ans[A * C + B]))
