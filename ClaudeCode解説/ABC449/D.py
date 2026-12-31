import numpy as np

L, R, D, U = map(int, input().split())
k = np.abs(np.arange(L, R + 1))
a = np.maximum(D, -k)
b = np.maximum(np.minimum(U, k), a - 1)  # 範囲が空なら、個数を 0 にする


def even(a, b):  # a 以上 b 以下の偶数の個数
    return b // 2 - (a - 1) // 2


black = np.where(k % 2 == 0, b - a + 1, 0) + even(D, U) - even(a, b)
print(int(black.sum()))
