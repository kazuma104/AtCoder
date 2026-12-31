import sys
import numpy as np


def battle(a, b):  # 直線 b + q (a - b) の上側の、一番低い値と、それを決める直線
    slope = a - b
    l = int(np.argmax(b * 2000000 + a))  # q = 0 で一番高い
    if slope[l] >= 0:
        return float(b[l]), (l,)
    r = int(np.argmax(a * 2000000 + b))  # q = 1 で一番高い
    if slope[r] <= 0:
        return float(a[r]), (r,)
    while True:
        q = (b[l] - b[r]) / (slope[r] - slope[l])
        value = b[l] + q * slope[l]
        line = b + q * slope
        m = int(np.argmax(line))
        if line[m] <= value + 1e-6:
            return float(value), (l, r)
        if slope[m] < 0:
            l = m
        elif slope[m] > 0:
            r = m
        else:
            return float(b[m]), (m,)


def game(V):  # V[i][j] = 青木くんが i、高橋くんが j を選んだときの値
    n = len(V)
    # 直線 x a + y b + z = 0
    lines = [V[i] - V[k] for i in range(n) for k in range(i)]
    lines = [(x - z, y - z, z) for x, y, z in lines]
    lines += [(1, 0, 0), (0, 1, 0), (1, 1, -1)]
    L = np.array(lines, dtype=float)
    x, y, z = L[:, 0], L[:, 1], L[:, 2]
    det = np.subtract.outer(np.zeros(len(L)), np.zeros(len(L))) + np.outer(x, y) - np.outer(y, x)
    ok = np.abs(det) > 1e-9
    a = (np.outer(y, z) - np.outer(z, y))[ok] / det[ok]
    b = (np.outer(z, x) - np.outer(x, z))[ok] / det[ok]
    ok = (a > -1e-9) & (b > -1e-9) & (a + b < 1 + 1e-9)
    P = np.array([a[ok], b[ok], 1 - a[ok] - b[ok]])
    return (V @ P).min(axis=0).max()


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    p = 1
    for _ in range(int(data[0])):
        N = int(data[p])
        X = data[p + 1:p + 1 + 3 * N].reshape(N, 3).T
        p += 1 + 3 * N
        columns = [(X[1], X[2]), (X[0], X[2]), (X[0], X[1])]
        base = []
        special = {}  # 意味のある BAN -> 3 通りの値
        for j in range(3):
            a, b = columns[j]
            value, support = battle(a, b)
            base.append(value)
            for i in support:
                special.setdefault(i, {})[j] = battle(np.delete(a, i), np.delete(b, i))[0]
        rows = [[s.get(j, base[j]) for j in range(3)] for s in special.values()]
        if len(special) < N:
            rows.append(base)
        print(game(np.array(rows)) / 10**6)


main()
