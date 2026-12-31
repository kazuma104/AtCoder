import sys
import numpy as np
input = sys.stdin.readline

N, K = map(int, input().split())
size = 2 * K
table = np.zeros((size, size), dtype=np.int64)
for _ in range(N):
    x, y, c = input().split()
    x, y = int(x), int(y)
    if c == "W":  # 白の希望は、K ずらして黒の希望にする
        x += K
    table[x % size][y % size] += 1

# 端をまたぐ場合のために 2×2 枚に広げ、二次元累積和を作る
wide = np.tile(table, (2, 2))
total = np.zeros((2 * size + 1, 2 * size + 1), dtype=np.int64)
total[1:, 1:] = wide.cumsum(axis=0).cumsum(axis=1)


def squares(dx, dy):
    # 左上 (i+dx, j+dy) から K×K の正方形の合計を、全部の i, j について求める
    top = slice(dx, dx + K)
    bottom = slice(dx + K, dx + 2 * K)
    left = slice(dy, dy + size)
    right = slice(dy + K, dy + K + size)
    return total[bottom, right] - total[top, right] - total[bottom, left] + total[top, left]


# 黒い正方形は、左上と右下の2つ
print(int((squares(0, 0) + squares(K, K)).max()))
