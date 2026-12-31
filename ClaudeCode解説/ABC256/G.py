import numpy as np

N, D = map(int, input().split())
MOD = 998244353
c = [1]  # C(D-1, k)
for k in range(D - 1):
    c.append(c[-1] * (D - 1 - k) % MOD * pow(k + 1, MOD - 2, MOD) % MOD)
# w - a - b を 0 〜 D+1 で考えるため、前後に 0 を付ける
line = np.array([0, 0] + c + [0, 0], dtype=np.int64)
p = line[2:]  # C(D-1, w)（a = b = 0）
q = line[1:-1]  # C(D-1, w-1)（どちらか片方が白）
r = line[:-2]  # C(D-1, w-2)（a = b = 1）


def multiply(x, y):  # 左右対称な 2×2 行列 (p q / q r) の掛け算
    p1, q1, r1 = x
    p2, q2, r2 = y
    cross = q1 * q2 % MOD
    return ((p1 * p2 + cross) % MOD, (p1 * q2 + q1 * r2) % MOD, (cross + r1 * r2) % MOD)


one = np.ones_like(p)
result = (one, 0 * one, one)
power = (p, q, r)
while N > 0:
    if N & 1:
        result = multiply(result, power)
    power = multiply(power, power)
    N >>= 1
print(int((result[0] + result[2]).sum() % MOD))
