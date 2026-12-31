# ABC348 G - Max (Sum - Max)

[問題ページ](https://atcoder.jp/contests/abc348/tasks/abc348_g) ／ [コード](./G.py) ／ [一覧へ戻る](../README.md)

**使う考え方：B の順に並べて、最大を1つ決める**

## 問題の要約

N 個の (A_i, B_i) から k 個を選びます。`（A の合計） − （B の最大値）` の最大を、k = 1〜N の全部について求めてください。

- N ≤ 2×10^5

## 考え方

### 最大の B を決める

B の小さい順に並べます。i 番目を「B の最大」とすると、残りの k − 1 個は、i より前から、A の大きい順に選びます。

```
g(k, i) = （i より前の、A の大きい方から k − 1 個の合計） + A_i − B_i
```

の、i についての最大が答えです。（実際の最大の B が i 番目より小さくても、値が小さくなるだけなので問題ない）

### 最適な i は、k とともに大きくなる

k が大きくなると、一番よい i も右に動きます（単調性）。だから、**分割統治**が使えます。真ん中の k について一番よい i を探し、小さい k はそれより左、大きい k はそれより右だけを調べます。

調べる回数は O(N log N) です。

### 「大きい方から k − 1 個の合計」

i より前の範囲での合計は、A の値を番号にした**永続セグメント木**や、分割統治の中で i を少しずつ動かす BIT で計算できます。

ここでは、分割統治の左右の端を動かす代わりに、値の順位のビットごとに分けた**ウェーブレット行列**を numpy で作り、分割統治の同じ段の全部の (k, i) をまとめて計算します。

## 小さい例で確認

入力
```text
3
4 1
5 6
3 2
```

出力
```text
3
5
6
```

k = 1 は 4 − 1、k = 2 は 4 + 3 − 2、k = 3 は 12 − 6 です。

## コード

```python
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
```

計算量：O(N log² N)

## 間違えやすいところ

- k 個選ぶには、i より前に k − 1 個以上なければなりません。

## 覚えておきたいこと

一番よい場所が、番号とともに一方向に動くなら、**分割統治**で調べる範囲を減らす（Monotone Maxima）。
