import sys
import numpy as np


def main():
    data = sys.stdin.read().split()
    K = int(data[0])
    N = int(data[K + 1])
    T = data[K + 2]
    L = len(T)
    eps, shift = [], []
    for w in data[1:K + 1]:
        e, s = 1, 0
        for c in w:
            if c == "a":
                s += e
            else:
                s -= e
                e = -e
        eps.append(e)
        shift.append(s % L)
    e = 1
    for x in eps:
        e *= x
    eps.append(e)  # 番号 0 〜 K が 1 周期

    def coefficients(i):  # S_i（番号は 0 から）を作るときの、前の K 個の係数
        row = []
        e = 1
        for j in range(1, K + 1):
            row.append(e)
            e *= eps[(i - j) % (K + 1)]
        return np.array(row, dtype=np.float64)

    def times(A, B):
        return (A @ B) % L

    if N <= K:
        e, s = eps[N - 1], shift[N - 1]
    else:
        q, r = divmod(N - K, K + 1)
        # 1 周期分の行列。M の行 j は、「j 個前の s」を最初の組で表したもの
        M = np.eye(K)
        for i in range(K, 2 * K + 1):
            row = (coefficients(i) @ M) % L
            M = np.concatenate((row[None, :], M[:-1]))
        v = np.array(shift[::-1], dtype=np.float64)  # 1 つ前、2 つ前、…
        while q:
            if q & 1:
                v = times(M, v)
            M = times(M, M)
            q >>= 1
        for i in range(K, K + r):
            v = np.concatenate(([coefficients(i) @ v % L], v[:-1]))
        e, s = eps[(N - 1) % (K + 1)], int(v[0])
    print("".join([T[(e * p + s) % L] for p in range(L)]))


main()
