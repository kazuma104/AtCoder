import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.buffer.read().split()))
    N, M = data[0], data[1]
    A = data[2:2 + 2 * N:2]
    B = data[3:2 + 2 * N:2]
    pairs = {(x - 1, y - 1) for x, y in zip(data[2 + 2 * N::2], data[3 + 2 * N::2])}
    for x, y in pairs:
        if x == y and A[x] < B[x]:
            A[x], B[x] = B[x], A[x]
    gain = [b - a for a, b in zip(A, B)]  # 実際の 2 倍
    good = [i for i in range(N) if gain[i] > 0]
    bad = [i for i in range(N) if gain[i] <= 0]
    touched = set()
    near = {i: set() for i in range(N)}
    for x, y in pairs:
        near[x].add(y)
        near[y].add(x)
        if x != y and gain[x] > 0 and gain[y] > 0:
            touched |= {x, y}
    base = sum(gain[i] for i in touched)
    good = [i for i in good if i not in touched]
    if len(bad) <= len(good):
        S = np.arange(1 << len(bad))
        total = np.zeros(len(S), dtype=np.int64)
        for k, i in enumerate(bad):
            total += (S >> k & 1) * gain[i]
        for i in good:
            mask = sum(1 << k for k, j in enumerate(bad) if j in near[i])
            total += ((S & mask) != 0) * gain[i]
        best = int(total.max())
    else:
        S = np.arange(1 << len(good))
        cost = np.full(len(S), 10**9, dtype=np.int64)
        cost[0] = 0
        for i in bad:
            mask = sum(1 << k for k, j in enumerate(good) if j in near[i])
            cost = np.minimum(cost, cost[S & ~mask] - gain[i])
        total = -cost
        for k, i in enumerate(good):
            total += (S >> k & 1) * gain[i]
        best = int(total.max())
    print(sum(A) + (base + best) / 2)


main()
