import sys
import numpy as np


def main():
    data = list(map(int, sys.stdin.read().split()))
    N, M = data[0], data[1]
    P, V = data[2::2], data[3::2]

    def add(dp, p, v):  # 商品を1つ加えた表を作る
        new = dp.copy()
        np.maximum(new[p:], dp[:M + 1 - p] + v, out=new[p:])
        return new

    suf = [None] * (N + 1)
    suf[N] = np.zeros(M + 1, dtype=np.int64)
    for i in range(N - 1, 0, -1):
        suf[i] = add(suf[i + 1], P[i], V[i])
    pre = np.zeros(M + 1, dtype=np.int64)
    ans = []
    for i in range(N):
        after = suf[i + 1][::-1]  # after[w] = suf[M - w]
        without = int((pre + after).max())
        use = int((pre[:M + 1 - P[i]] + after[P[i]:]).max()) + V[i]
        ans.append("A" if use > without else "B" if use == without else "C")
        pre = add(pre, P[i], V[i])
        suf[i + 1] = None  # もう使わない
    print("".join(ans))


main()
