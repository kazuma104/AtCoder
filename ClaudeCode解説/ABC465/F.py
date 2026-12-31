import sys
import numpy as np


def main():
    data = sys.stdin.buffer.read().split()
    N = int(data[0])
    S = np.array(data[1:1 + 2 * N:2], dtype=np.int64)
    V = np.array(data[2:2 + 2 * N:2], dtype=np.int64)
    Q = int(data[1 + 2 * N])
    X = np.array(data[2 + 2 * N::2], dtype=np.int64)
    Y = np.array(data[3 + 2 * N::2], dtype=np.int64)

    def digits(A):  # 上の桁から順に
        return [A // 10**k % 10 for k in range(5, -1, -1)]

    # 累積和。先頭に 0 を 1 つ付けて、11^6 の大きさにする
    total = np.zeros((11,) * 6, dtype=np.int64)
    total[tuple(d + 1 for d in digits(S))] = V
    for axis in range(6):
        total = np.cumsum(total, axis=axis)
    total = total.ravel()
    x, y = digits(X), digits(Y)
    ans = np.zeros(Q, dtype=np.int64)
    for mask in range(64):
        place = np.zeros(Q, dtype=np.int64)
        sign = 1
        for k in range(6):
            if mask >> k & 1:
                place = place * 11 + x[k]
                sign = -sign
            else:
                place = place * 11 + y[k] + 1
        ans += sign * total[place]
    for k in range(6):
        ans[x[k] > y[k]] = 0
    print("\n".join(map(str, ans.tolist())))


main()
