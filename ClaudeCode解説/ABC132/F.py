import numpy as np

N, K = map(int, input().split())
MOD = 10**9 + 7

size = []  # N // x が同じ数の個数（x の小さい順）
x = 1
while x <= N:
    end = N // (N // x)  # 商が同じ最後の数
    size.append(end - x + 1)
    x = end + 1
size = np.array(size, dtype=np.int64)

dp = size % MOD
for _ in range(K - 1):
    total = np.cumsum(dp) % MOD
    dp = size * total[::-1] % MOD
print(int(dp.sum() % MOD))
