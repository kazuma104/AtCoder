import numpy as np

N = int(input())
one = np.zeros(26, dtype=np.int64)
two = np.zeros((26, 26), dtype=np.int64)
three = np.zeros((26, 26, 26), dtype=np.int64)
tables = [None, one, two, three]
for _ in range(N):
    t, p = input().split()
    tables[len(t)][tuple(ord(c) - 97 for c in t)] = int(p)

ans = int(one.max())
dp = one[:, None] + one[None, :] + two  # 2 文字の文字列 ab の点数
gain = one + two[None, :, :] + three  # ab の後ろに c を付けたときの点数
infinite = True
for _ in range(26 * 26 + 1):
    new = np.maximum(dp, (dp[:, :, None] + gain).max(axis=0))  # 最後の 2 文字が bc
    if (new == dp).all():
        infinite = False
        break
    dp = new
print("Infinity" if infinite else max(ans, int(dp.max())))
