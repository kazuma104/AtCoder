import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, C, K = data[:3]
    groups = [[] for _ in range(C + 1)]
    for i in range(N):
        groups[data[3 + 2 * i]].append(data[4 + 2 * i])

    # 個数の積が同じくらいになるように、2 つに分ける
    X = np.zeros(1, dtype=np.int64)
    Y = np.zeros(1, dtype=np.int64)
    for g in sorted(groups[1:], key=len, reverse=True):
        g = np.array(g, dtype=np.int64)
        if len(X) <= len(Y):
            X = (X[:, None] ^ g).ravel()
        else:
            Y = (Y[:, None] ^ g).ravel()
    if len(X) > len(Y):
        X, Y = Y, X
    X.sort()
    Y.sort()

    low = np.zeros(len(X), dtype=np.int64)  # x ごとの、Y の範囲
    high = np.full(len(X), len(Y), dtype=np.int64)
    ans = 0
    for b in range(59, -1, -1):
        # 範囲の中で、ビット b が 1 になる最初の場所
        prefix = ((X ^ ans) >> (b + 1)) << 1 | 1
        middle = np.searchsorted(Y, prefix << b)
        y_one = high - middle  # Y のビットが 1 の個数
        x_bit = (X >> b & 1).astype(bool)
        # XOR のビットを 1 にするには、x と y のビットが違えばよい
        count = int(np.where(x_bit, middle - low, y_one).sum())
        if count >= K:
            ans |= 1 << b
            choose_one = ~x_bit
        else:
            K -= count
            choose_one = x_bit
        low = np.where(choose_one, middle, low)
        high = np.where(choose_one, high, middle)
        alive = low < high  # 相手がいなくなった x は捨てる
        X, low, high = X[alive], low[alive], high[alive]
    print(ans)


main()
