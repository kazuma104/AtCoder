import numpy as np

H, W = map(int, input().split())
MOD = 998244353
SIZE = 1 << H
T = np.zeros((SIZE, SIZE), dtype=np.int64)


def fill(start, used, row, after):
    # row 行目から下を埋める。after は次の列の埋まるマス
    if row == H:
        T[after, start] += 1
        return
    if used >> row & 1:
        fill(start, used, row + 1, after)
        return
    fill(start, used, row + 1, after)  # 半畳
    fill(start, used, row + 1, after | 1 << row)  # 横の畳
    if row + 1 < H and not used >> (row + 1) & 1:  # 縦の畳
        fill(start, used, row + 2, after)


for s in range(SIZE):
    fill(s, s, 0, 0)


def multiply(X, Y):
    # あふれないように、上と下に分けて掛ける
    return ((X >> 15) @ Y % MOD * 32768 + (X & 32767) @ Y) % MOD


v = np.zeros((SIZE, 1), dtype=np.int64)
v[0] = 1
while W > 0:
    if W % 2 == 1:
        v = multiply(T, v)
    T = multiply(T, T)
    W //= 2
print(int(v[0, 0]))
