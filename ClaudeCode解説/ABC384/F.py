import numpy as np

N = int(input())
A = np.array(input().split(), dtype=np.int64)


def pair_sum(k):
    m = 1 << k
    r = A % m
    order = np.sort(r)
    partner = -r % m
    count = np.searchsorted(order, partner, side="right") - np.searchsorted(order, partner)
    twice = 2 * int((A * count).sum())  # (i, j) と (j, i) の両方を数えたもの
    same = 2 * int(A[2 * A % m == 0].sum())
    return (twice + same) // 2


S = [pair_sum(k) for k in range(27)]
print(sum((S[k] - S[k + 1]) >> k for k in range(26)))
