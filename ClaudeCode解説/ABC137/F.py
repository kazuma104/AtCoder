import numpy as np

p = int(input())
a = np.array(input().split(), dtype=np.int64)
ones = np.nonzero(a)[0]  # a_i = 1 である i
base = -ones % p

# C(p-1, k) を p で割った余り
comb = [1] * p
for k in range(1, p):
    comb[k] = comb[k - 1] * (p - k) * pow(k, p - 2, p) % p

b = [0] * p
power = np.ones(len(ones), dtype=np.int64)  # (-i)^e
for e in range(p):
    k = p - 1 - e
    b[k] = -comb[k] * int(power.sum()) % p
    power = power * base % p
b[0] = (b[0] + len(ones)) % p  # 「1 − ...」の 1 の分
print(*b)
