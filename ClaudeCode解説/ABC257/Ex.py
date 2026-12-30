import sys
import numpy as np


def main():
    data = np.array(sys.stdin.read().split(), dtype=np.int64)
    N, K = int(data[0]), int(data[1])
    C = data[2:2 + N]
    A = data[2 + N:].reshape(N, 6)
    x = A.sum(axis=1)
    y = 6 * (A * A).sum(axis=1) - x * x - 36 * C

    best = -10**30

    def choose(t):  # t * X + Y を最大にする K 個
        nonlocal best
        chosen = np.argpartition(-(t * x + y), K - 1)[:K]
        X, Y = int(x[chosen].sum()), int(y[chosen].sum())
        best = max(best, X * X + Y)
        return X, Y

    lo, hi = 0, 2 * int(x.max()) * K
    stack = [(lo, choose(lo), hi, choose(hi))]
    while stack:
        lo, (X1, Y1), hi, (X2, Y2) = stack.pop()
        if hi - lo <= 1 or X1 >= X2:
            continue
        m = (Y1 - Y2) // (X2 - X1)  # 2 つの直線が交わる所
        m = min(max(m, lo), hi - 1)
        # m と m+1 で、今の 2 つより良い組があるか
        left = choose(m)
        if m * left[0] + left[1] > max(m * X1 + Y1, m * X2 + Y2):
            stack.append((lo, (X1, Y1), m, left))
        right = choose(m + 1)
        if (m + 1) * right[0] + right[1] > max((m + 1) * X1 + Y1, (m + 1) * X2 + Y2):
            stack.append((m + 1, right, hi, (X2, Y2)))
    MOD = 998244353
    print(best % MOD * pow(36, MOD - 2, MOD) % MOD)


main()
