import sys
import numpy as np


def main():
    data = np.array(sys.stdin.buffer.read().split(), dtype=np.int64)
    N = int(data[0])
    A, B = data[1::2], data[2::2]
    order = np.argsort(B, kind="stable")
    A, B = A[order], B[order]
    # 大きい順の順位（0 が一番大きい）
    rank = np.empty(N, dtype=np.int64)
    by_value = np.argsort(-A, kind="stable")
    rank[by_value] = np.arange(N)
    values = A[by_value]
    LOG = N.bit_length()
    levels = []
    r = rank
    for b in range(LOG - 1, -1, -1):
        is_zero = (r >> b & 1) == 0
        zero = np.concatenate([[0], np.cumsum(is_zero)])
        total = np.concatenate([[0], np.cumsum(np.where(is_zero, values[r], 0))])
        levels.append((zero, total, int(zero[-1])))
        r = np.concatenate([r[is_zero], r[~is_zero]])
    last = np.concatenate([[0], np.cumsum(values[r])])  # 全部のビットを見た後の並び

    def top_sum(i, k):  # 先頭 i 個のうち、大きい方から k 個の合計
        l = np.zeros_like(i)
        r = i.copy()
        k = k.copy()
        s = np.zeros_like(i)
        for zero, total, zeros in levels:
            zl, zr = zero[l], zero[r]
            c = zr - zl  # ビットが 0（大きい方）の個数
            go = k >= c
            s += np.where(go, total[r] - total[l], 0)
            k -= np.where(go, c, 0)
            l = np.where(go, l - zl + zeros, zl)
            r = np.where(go, r - zr + zeros, zr)
        return s + last[l + k] - last[l]

    value = A - B
    answer = np.zeros(N + 1, dtype=np.int64)
    # 分割統治を、同じ段ごとにまとめて行う。k は [kl, kr)、i は [il, ir]
    kl, kr = np.array([1]), np.array([N + 1])
    il, ir = np.array([0]), np.array([N - 1])
    while len(kl):
        mid = (kl + kr) // 2
        low = np.maximum(il, mid - 1)  # i より前に k - 1 個必要
        width = ir - low + 1
        # (k, i) の組を全部並べる
        start = np.concatenate([[0], np.cumsum(width)])
        group = np.repeat(np.arange(len(mid)), width)
        i = np.arange(start[-1]) - start[group] + low[group]
        g = top_sum(i, mid[group] - 1) + value[i]
        best = np.maximum.reduceat(g, start[:-1])
        answer[mid] = best
        where = np.flatnonzero(g == best[group])
        first = np.searchsorted(where, start[:-1])
        opt = i[where[first]]
        # 左半分と右半分に分ける
        kl, kr = np.concatenate([kl, mid + 1]), np.concatenate([mid, kr])
        il, ir = np.concatenate([il, opt]), np.concatenate([opt, ir])
        ok = kl < kr
        kl, kr, il, ir = kl[ok], kr[ok], il[ok], ir[ok]
    print("\n".join(map(str, answer[1:].tolist())))


main()
