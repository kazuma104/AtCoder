import numpy as np

N = int(input())
A = np.array(input().split(), dtype=np.int64)
MOD = 10**9 + 7

ans = 0
for k in range(60):
    ones = int((A >> k & 1).sum())  # k 桁目が 1 である数の個数
    ans += ones * (N - ones) * 2**k
print(ans % MOD)
