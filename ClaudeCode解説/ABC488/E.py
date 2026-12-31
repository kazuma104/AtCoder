import sys
import numpy as np


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    N, K = int(data[0]), int(data[1])
    S = np.concatenate(([0], np.cumsum(data[2:])))
    M = N + 1
    place = np.arange(M)
    B = N.bit_length()

    def inversions(P):
        rank = np.empty(M, dtype=np.int64)
        rank[np.argsort(P, kind="stable")] = place
        total = 0
        ones = np.zeros(M + 1, dtype=np.int64)
        for b in range(B - 1, -1, -1):
            bit = rank >> b & 1
            np.cumsum(bit, out=ones[1:])
            start = place >> (b + 1) << (b + 1)  # グループの始まり
            before = ones[:-1] - ones[start]  # グループの中で、前にある 1 の個数
            total += int((before * (1 - bit)).sum())
            to = np.where(bit, start + (1 << b) + before, place - before)
            new = np.empty(M, dtype=np.int64)
            new[to] = rank
            rank = new
        return total

    low, high = 0, 10**9  # 平均が low + 1 より小さい部分は、K 個未満（low = 0 も同じ）
    while high - low > 1:
        mid = (low + high) // 2
        if inversions(S - place * (mid + 1)) >= K:
            high = mid
        else:
            low = mid
    print(high)


main()
