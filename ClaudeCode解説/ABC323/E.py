import numpy as np

N, X = map(int, input().split())
T = list(map(int, input().split()))
MOD = 998244353
inv = pow(N, MOD - 2, MOD)
count = np.zeros(X + 1, dtype=np.int64)  # 長さごとの曲の個数
for t in T:
    if t <= X:
        count[t] += 1
p = np.zeros(X + 1, dtype=np.int64)
p[0] = 1
for t in range(X):
    x = int(p[t]) * inv % MOD
    if x:
        p[t:] = (p[t:] + x * count[:X + 1 - t]) % MOD
print(int(p[max(0, X - T[0] + 1):].sum()) % MOD * inv % MOD)
