import sys
from bisect import bisect_right
import numpy as np


def main():
    data = sys.stdin.buffer.read().split()
    N = int(data[0])
    A = np.array(data[1:N + 1], dtype=np.int64)
    values = np.sort(A)
    rank = np.empty(N, dtype=np.int64)
    rank[np.argsort(A, kind="stable")] = np.arange(N)
    LOG = N.bit_length()
    levels = []
    for b in range(LOG - 1, -1, -1):
        is_zero = (rank >> b & 1) == 0
        zero = np.concatenate([[0], np.cumsum(is_zero)])
        total = np.concatenate([[0], np.cumsum(np.where(is_zero, values[rank], 0))])
        levels.append((b, zero.tolist(), total.tolist(), int(zero[-1])))
        rank = np.concatenate([rank[is_zero], rank[~is_zero]])
    values = values.tolist()
    Q = int(data[N + 1])
    out = []
    ans = 0
    p = N + 2
    for _ in range(Q):
        l = (int(data[p]) ^ ans) - 1
        r = int(data[p + 1]) ^ ans
        k = bisect_right(values, int(data[p + 2]) ^ ans)
        p += 3
        ans = 0
        for b, zero, total, zeros in levels:
            if k >> b & 1:
                ans += total[r] - total[l]
                l += zeros - zero[l]
                r += zeros - zero[r]
            else:
                l = zero[l]
                r = zero[r]
        out.append(ans)
    print("\n".join(map(str, out)))


main()
