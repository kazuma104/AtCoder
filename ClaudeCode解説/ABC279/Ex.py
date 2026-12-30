import numpy as np

N, M = map(int, input().split())
P = 200003
fact = [1] * P
for i in range(1, P):
    fact[i] = fact[i - 1] * i % P
inv = [1] * P
inv[P - 1] = pow(fact[P - 1], P - 2, P)
for i in range(P - 1, 0, -1):
    inv[i - 1] = inv[i] * i % P
fact = np.array(fact, dtype=np.int64)
inv = np.array(inv, dtype=np.int64)


def comb(n, r):  # リュカの定理。n と r は配列
    result = np.ones(len(n), dtype=np.int64)
    while n.any():
        a, b = n % P, r % P
        c = fact[a] * inv[b] % P * inv[a - b] % P
        result = result * np.where(a >= b, c, 0) % P
        n, r = n // P, r // P
    return result


m = M - N
limit = int((2 * m / 3) ** 0.5) + 3
j = np.arange(-limit, limit + 1, dtype=np.int64)
t = m - j * (3 * j - 1) // 2
ok = t >= 0
j, t = j[ok], t[ok]
value = comb(t + 2 * N - 1, t)
print(int(np.where(j % 2 == 0, value, -value).sum() % P))
